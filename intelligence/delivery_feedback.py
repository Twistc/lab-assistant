"""Keep actionable validation failures visible when the full report is archived."""


def next_action(report):
    if report.get('status') == 'invalid_contract':
        return '先纠正清单字段；未保存的清单重新 declare，已保存的无效字段用 correct；不要为清单错误重写文档或降低用户要求。'
    evidence = report.get('evidence', {})
    if evidence.get('status') in ('needs_revision', 'unverified') and evidence.get('remaining_reviews') == 0 and report.get('status') != 'failed':
        return '本轮内容审阅额度已用完，停止新增修订或重复 verify；如实交付当前草稿和未解决问题，不得声称全部完成或事实已核实。'
    if report.get('status') == 'failed' or evidence.get('status') == 'needs_revision':
        return ('修复 file_errors 和 evidence.issues 中的全部问题，保留用户标题及字数要求。'
                '缺证事实须补原文或删除过度断言，不能只加免责声明。若反馈指出未回答原题，建议稿不能代替现实调研，无法补齐就部分交付。'
                '“据观察”“一般认为”“据公开报道”仍是事实断言，不能代替原文。普通 Word 可直接 write_document 传完整修订正文。'
                '改生成脚本或草稿后必须运行脚本，重新生成实际交付文件，再 verify；不要仅改源文件就交付。')
    if report.get('coverage_gaps'):
        return '生成或明确指定要求格式的实际交付文件，再 verify；脚本不代替文档。'
    if evidence.get('status') == 'unverified':
        return '内容审阅尚未完成，查看 reason；不可声称事实已核实，也不要重复核验未改变的文件来掩盖未知状态。'
    return '已列检查已完成；warnings 是说明或建议，勿反复返工。按实际结果直接交付，未覆盖的内容不声称已核实。'


def compact_report(report):
    """A bounded control summary, not a replacement for the recoverable report."""
    evidence = report.get('evidence', {})
    errors = [{'path': f['path'], 'status': f['status'], 'errors': f.get('errors', [])[:4]}
              for f in report.get('files', []) if f.get('errors')]
    issues = [{'path': f['path'], **i} for f in evidence.get('files', []) for i in f.get('issues', [])]
    return {'status': report.get('status'), 'file_errors': errors[:4], 'error_file_count': len(errors),
            'coverage_gaps': report.get('coverage_gaps', [])[:3],
            'evidence': {'status': evidence.get('status'), 'issue_count': len(issues),
                         'remaining_reviews': evidence.get('remaining_reviews'),
                         'issues': [{k: str(i.get(k, ''))[:220] for k in ('path', 'paragraph', 'text', 'reason')}
                                    for i in issues[:6]],
                         'reasons': [f['reason'] for f in evidence.get('files', []) if f.get('reason')][:4]},
            'next_action': next_action(report)}


def incomplete_document_response(report, has_files=True):
    """Use measured outcomes when the model incorrectly calls unknown a pass."""
    lines = ['部分完成。本轮文件已保留，尚有未通过的交付要求。' if has_files else '本轮尚未生成要求的交付文件。']
    lines.extend(report.get('coverage_gaps', [])[:3])
    for f in report.get('files', []):
        if f.get('purpose') == 'auxiliary':
            continue
        metrics = f.get('metrics', {})
        if 'chars' in metrics and 'han_chars' in metrics:
            lines.append(f"{f['path']}：{metrics['chars']} 个非空白字符（含标点）、{metrics['han_chars']} 个汉字。")
        if f.get('errors'):
            lines.append(f"{f['path']}：" + '；'.join(f['errors'][:3]))
        if len(lines) >= 5:
            break
    evidence = report.get('evidence', {})
    if evidence.get('status') == 'needs_revision':
        lines.append('内容审阅仍有未通过项：可能缺少原文、与来源矛盾或未回答原题，不能当作完整且已核实的报告。')
        for f in evidence.get('files', [])[:2]:
            if f.get('coverage', {}).get('status') == 'partial':
                lines.append('未完成：' + f['coverage']['reason'])
            for issue in [i for i in f.get('issues', []) if i.get('paragraph') != 'task'][:2]:
                lines.append('待核对「' + str(issue.get('text', ''))[:110] + '」：' + str(issue.get('reason', '缺少依据'))[:160])
    elif evidence.get('status') == 'unverified':
        lines.append('最新文件尚未完成内容审阅；问题列表为空也不代表通过。')
        for item in evidence.get('files', [])[:2]:
            reason = item.get('reason')
            if reason:
                lines.append('尚待核验：' + ('本轮剩余额度不足以完成资料审阅。' if reason == 'review_budget_reserved' else reason))
    return '\n\n'.join(lines)
