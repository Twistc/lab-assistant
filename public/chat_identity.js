/* A repeated sentence is a new message unless its delivery identity is the same. */
(function (root) {
  "use strict";
  function requestId() {
    if (root.crypto && root.crypto.randomUUID) return root.crypto.randomUUID();
    return "send-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2) + Math.random().toString(36).slice(2);
  }
  function keys(message) {
    var kind = message.type || message.role || "message";
    var result = [];
    if (message.id != null) result.push(kind + "|db|" + message.id);
    if (message.request_id && !message.process && (kind === "you" || kind === "ai")) result.push(kind + "|request|" + message.request_id);
    // Old persisted messages have IDs; old transient/process records only get exact matching.
    // No prefix or time-bucket matching: equal text is valid in separate turns.
    if (!result.length && message.ts != null) result.push(kind + "|legacy|" + message.ts + "|" + JSON.stringify([
      message.text, message.name, message.steps, message.attachments,
    ]));
    return result;
  }
  function dedupe(messages) {
    var seen = new Map(), result = [];
    messages.forEach(function (message) {
      if (message.working || (message.type === "proc" && message.live)) {
        result.push(message);
        return;
      }
      var aliases = keys(message), found;
      aliases.some(function (key) { found = seen.get(key); return found !== undefined; });
      if (found !== undefined) {
        Object.assign(result[found], message);
      } else {
        found = result.length;
        result.push(message);
      }
      aliases.forEach(function (key) { seen.set(key, found); });
      keys(result[found]).forEach(function (key) { seen.set(key, found); });
    });
    return result;
  }
  function contains(messages, candidate) {
    var aliases = new Set(keys(candidate));
    return messages.some(function (message) {
      return !message.working && keys(message).some(function (key) { return aliases.has(key); });
    });
  }
  function stepKeys(step) {
    var result = [], kind = step.kind || "step";
    if (step.mid != null) result.push(kind + "|db|" + step.mid);
    // Cached process bubbles predate mid. Keep their call ID + original time
    // as an alias so the first sync after an upgrade also repairs duplicates.
    var call = step.args && step.args.tool_call_id;
    if (kind === "tool" && call && step.ts != null) result.push(kind + "|call|" + call + "|" + Number(step.ts).toFixed(3));
    if (kind === "inter" && step.ts != null) result.push(kind + "|text|" + step.ts + "|" + step.text);
    return result;
  }
  function dedupeProcess(messages) {
    var seen = new Map(), result = [];
    messages.forEach(function (message) {
      // DB message IDs are unique across the conversation, including interjections.
      if (message.type !== "proc" || message.live) { result.push(message); return; }
      var steps = [];
      (message.steps || []).forEach(function (step) {
        var aliases = stepKeys(step), existing;
        aliases.some(function (key) {
          var match = seen.get(key);
          if (!match || (match.mid != null && step.mid != null && match.mid !== step.mid)) return false;
          existing = match;
          return true;
        });
        if (existing) {
          var text = existing.text;
          Object.assign(existing, step);
          if (!existing.text && text) existing.text = text;
        } else {
          existing = Object.assign({}, step);
          steps.push(existing);
        }
        stepKeys(existing).concat(aliases).forEach(function (key) { seen.set(key, existing); });
      });
      if (steps.length) {
        // A history page may supply the tail before POST supplies all earlier calls.
        var thoughts = steps.filter(s => s.kind === 'think' && Number.isInteger(s.mid)).sort((a,b)=>a.mid-b.mid);
        var cursor = 0;
        steps = steps.map(s => s.kind === 'think' && Number.isInteger(s.mid) ? thoughts[cursor++] : s);
        result.push(Object.assign({}, message, { steps: steps }));
      }
    });
    return result;
  }
  function placeProcessBeforeReply(messages, process, reply) {
    // Polling may already have inserted the saved reply before the live bubble.
    var list = messages.filter(m => m !== process);
    var pos = list.findIndex(m => m.role === 'ai' && !m.process && (
      (reply.id != null && m.id === reply.id) || (reply.request_id && m.request_id === reply.request_id)));
    list.splice(pos < 0 ? list.length : pos, 0, process);
    return list;
  }
  function alignProcessMessages(messages) {
    var list = messages.slice();
    // An incremental poll can append older process fragments after a final reply.
    // Only persisted IDs establish order; never move unknown text across user turns.
    for (var i = list.length - 1; i >= 0; i--) {
      var m = list[i];
      if (m.type !== 'proc' || m.live || m.working) continue;
      var ids = (m.steps || []).map(s=>s.mid).filter(Number.isInteger);
      if (!ids.length) continue;
      var start = i, maxId = Math.max(...ids);
      while (start > 0) {
        var prev = list[start - 1];
        if (prev.role === 'you' || prev.log || prev.event === 'delegation_result') break;
        start--;
      }
      for (var j = start; j < i; j++) {
        var reply = list[j];
        if (reply.role === 'ai' && !reply.process && !reply.live && !reply.working && Number.isInteger(reply.id) && reply.id >= maxId) {
          list.splice(i, 1); list.splice(j, 0, m); break;
        }
      }
    }
    return list;
  }
  var api = { requestId: requestId, dedupe: dedupe, contains: contains, dedupeProcess: dedupeProcess, placeProcessBeforeReply: placeProcessBeforeReply, alignProcessMessages: alignProcessMessages };
  root.ChatIdentity = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
})(typeof globalThis !== "undefined" ? globalThis : window);
