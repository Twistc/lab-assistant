"""Guard legacy unscoped memory entry points in role-bound model calls.

This is context isolation, not an OS sandbox: the personal app still offers file
and shell tools to its single trusted user.
"""
UNSCOPED_MEMORY_TOOLS = frozenset({
    "remember", "remember_knowledge", "edit_memory", "forget", "reinforce",
    "trace_memory", "build_self_narrative", "reflection_loop", "reflect", "check_memory_gaps",
})


def check_role_tool(name, args):
    from tools.task_context import get_current_topic, has_explicit_context
    if not has_explicit_context():
        return
    if name in UNSCOPED_MEMORY_TOOLS:
        raise ValueError("角色对话使用 personal_memory 管理独享/公共/项目记忆；旧全局记忆工具不可用于角色记忆")
    if name in {"read_topic_messages", "read_history_before", "get_topic_tree",
                "recall_by_topic", "expand_compressed", "organize_context"}:
        target = args.get("topic_id")
        current = get_current_topic()
        if target and target != current:
            from db import get_db
            from personal.store import get_personal
            matches = [row for row in get_db().list_topics() if row["id"].startswith(target)]
            if len(matches) != 1:
                raise ValueError("无法唯一确定来源对话")
            personal = get_personal()
            if personal.agent_id_for_topic(matches[0]["id"]) != personal.agent_id_for_topic(current):
                raise ValueError("其他角色的对话不自动共享，请让用户通过角色交接提供所需内容")


def filter_legacy_recall(rows):
    """Keep the shared file corpus; scope autobiographical and message recall."""
    from tools.task_context import get_current_topic, has_explicit_context
    if not has_explicit_context():
        return rows
    from personal.store import get_personal
    personal = get_personal()
    visible = personal.same_agent_topics(get_current_topic(), rows)
    visible_objects = {id(row) for row in visible}
    return [row for row in rows if row.get("_node_type") == "file" or id(row) in visible_objects]
