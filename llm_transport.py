"""Shared connection boundary for both streaming protocols.

The caller installs one call ledger; every real transport attempt consults it.
No new attempt starts after cancellation/deadline. In-flight OS reads still use
socket timeouts, so cancellation is cooperative, not a process kill.
"""
from contextvars import ContextVar
import json
import time
import urllib.error
import urllib.request

active_call = ContextVar('active_model_call', default=None)


def stop_reason(cancel_event):
    if cancel_event is not None and cancel_event.is_set():
        return 'cancelled'
    call = active_call.get()
    if call and call.remaining_seconds() <= 0:
        return '本轮已达到执行时间上限'
    return ''


def connect(config, messages, tools, url, body, headers, ssl_ctx, cancel_event, transient, log):
    call = active_call.get()
    if call:
        call.transport_entered = True
    attempts = max(1, min(int(config.connection_attempts), 10))
    for attempt in range(attempts):
        reason = stop_reason(cancel_event)
        if reason:
            yield {'type': 'error', 'error': reason, 'code': 'cancelled' if reason == 'cancelled' else 'deadline_exceeded'}
            return None
        try:
            from public_access import reserve_model_call
            # Refused attempts must not appear as external calls in the ledger.
            if call:
                call.check_attempt()
            reserve_model_call(messages, tools, body['max_tokens'])
            if call:
                body['max_tokens'] = call.start_attempt()
        except ValueError as error:
            yield {'type': 'error', 'error': str(error), 'code': 'model_budget_exhausted'}
            return None
        timeout = config.request_timeout
        if call:
            timeout = min(timeout, max(.001, call.remaining_seconds()))
        req = urllib.request.Request(url, data=json.dumps(body).encode('utf-8'), headers=headers, method='POST')
        try:
            return urllib.request.urlopen(req, timeout=timeout, context=ssl_ctx)
        except urllib.error.HTTPError as error:
            try:
                detail = error.read().decode('utf-8', errors='replace')
            finally:
                error.close()
            message = f'HTTP {error.code}: {detail}'
            if call:
                call.attempt_failed()
            log(message, error.code)
            yield {'type': 'error', 'error': message}
            return None
        except Exception as error:
            if call:
                call.attempt_failed()
            log(str(error), 0)
            if attempt >= attempts - 1 or not transient(error):
                yield {'type': 'error', 'error': str(error)}
                return None
            reason = stop_reason(cancel_event)
            if not reason and call:
                try:
                    call.check_attempt()
                except ValueError as exhausted:
                    reason = str(exhausted)
            if reason:
                yield {'type': 'error', 'error': reason}
                return None
            delay = 1.5 * (attempt + 1)
            if call:
                delay = min(delay, max(0, call.remaining_seconds()))
            if cancel_event is not None:
                cancel_event.wait(delay)
            else:
                time.sleep(delay)
    return None
