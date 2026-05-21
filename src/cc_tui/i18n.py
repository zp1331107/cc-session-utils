"""Internationalization support for cc-tui."""

from __future__ import annotations

import os

_current_lang = "en"

TRANSLATIONS: dict[str, dict[str, str]] = {
    # ── App ──
    "app.quit": {"en": "Quit", "ko": "종료", "zh": "退出"},
    "app.refresh": {"en": "Refresh", "ko": "새로고침", "zh": "刷新"},
    "app.refreshed": {"en": "Refreshed", "ko": "새로고침 완료", "zh": "已刷新"},
    "common.search_placeholder": {"en": "Filter / search...", "ko": "검색 / 필터...", "zh": "筛选 / 搜索..."},
    "common.sort": {"en": "Sort", "ko": "정렬", "zh": "排序"},
    # Tab names
    "tab.dashboard": {"en": "Dashboard", "ko": "대시보드", "zh": "仪表盘"},
    "tab.projects": {"en": "Projects", "ko": "프로젝트", "zh": "项目"},
    "tab.file_history": {"en": "File History", "ko": "파일 히스토리", "zh": "文件历史"},
    "tab.orphaned": {"en": "Orphaned", "ko": "고아 데이터", "zh": "孤立数据"},
    "tab.debug_todos": {"en": "Debug/Todos", "ko": "디버그/Todos", "zh": "调试/待办"},
    "tab.migrate": {"en": "Migrate", "ko": "마이그레이션", "zh": "迁移"},
    "tab.backups": {"en": "Backups", "ko": "백업", "zh": "备份"},
    # Confirm dialog
    "confirm.yes": {"en": "Confirm (y)", "ko": "확인 (y)", "zh": "确认 (y)"},
    "confirm.no": {"en": "Cancel (n)", "ko": "취소 (n)", "zh": "取消 (n)"},
    "confirm.bulk_delete": {
        "en": "Delete {count} selected {type}?",
        "ko": "선택한 {count}개 {type}를 삭제하시겠습니까?",
        "zh": "确认删除选中的 {count} 个{type}？",
    },
    "confirm.group_delete": {
        "en": "Delete {count} {type} in this group?",
        "ko": "이 그룹의 {count}개 {type}를 삭제하시겠습니까?",
        "zh": "确认删除此组中的 {count} 个{type}？",
    },
    # ── Dashboard ──
    "dash.loading": {"en": "Loading dashboard data...", "ko": "대시보드 데이터 로딩 중...", "zh": "正在加载仪表盘数据..."},
    "dash.loading_period": {"en": "Loading...", "ko": "로딩 중...", "zh": "加载中..."},
    "dash.total_cost": {"en": "Total Cost", "ko": "총 비용", "zh": "总费用"},
    "dash.top_projects": {"en": "Top Projects by Cost", "ko": "비용 상위 프로젝트", "zh": "费用排行"},
    "dash.top10": {"en": "Top 10", "ko": "상위 10개", "zh": "前 10 名"},
    "dash.data_overview": {"en": "Data Overview", "ko": "데이터 개요", "zh": "数据概览"},
    "dash.no_data": {"en": "(no data)", "ko": "(데이터 없음)", "zh": "（无数据）"},
    # ── Projects ──
    "proj.info": {
        "en": (
            "[bold]Projects[/] - .claude.json projects + sessions\n"
            "[dim]Expand folder to see sessions. Click session to preview conversation.\n"
            "[green]O[/]=folder exists  [red]X[/]=folder deleted/moved (config only)[/]"
        ),
        "ko": (
            "[bold]Projects[/] - .claude.json 프로젝트 + 세션\n"
            "[dim]폴더를 펼치면 세션 목록이 보입니다. 세션을 클릭하면 대화 내용을 미리봅니다.\n"
            "[green]O[/]=폴더 존재  [red]X[/]=폴더 삭제/이동됨(설정만 남음)[/]"
        ),
        "zh": (
            "[bold]项目[/] - .claude.json 项目 + 会话\n"
            "[dim]展开文件夹查看会话，点击会话可预览对话内容。选中项目后按 [bold]o[/] 接续最近对话[/]\n"
            "[green]O[/]=文件夹存在  [red]X[/]=文件夹已删除/移动（仅剩配置）"
        ),
    },
    "proj.select_hint": {
        "en": "Select a project or session",
        "ko": "프로젝트 또는 세션을 선택하세요",
        "zh": "请选择一个项目或会话",
    },
    "proj.filter_placeholder": {
        "en": "Filter projects by path...",
        "ko": "경로로 프로젝트 필터...",
        "zh": "按路径筛选项目...",
    },
    "proj.sort_path": {"en": "Path", "ko": "경로", "zh": "路径"},
    "proj.sort_cost": {"en": "Cost", "ko": "비용", "zh": "费用"},
    "proj.sort_status": {"en": "Status", "ko": "상태", "zh": "状态"},
    "proj.btn_sort": {"en": "Sort: {mode}", "ko": "정렬: {mode}", "zh": "排序: {mode}"},
    "proj.btn_trash_session": {"en": "Delete Session", "ko": "세션 삭제", "zh": "删除会话"},
    "proj.btn_remove_config": {"en": "Remove from Config", "ko": "설정에서 제거", "zh": "从配置中移除"},
    "proj.status_found": {"en": "[green]Found[/]", "ko": "[green]존재[/]", "zh": "[green]存在[/]"},
    "proj.status_missing": {
        "en": "[red]Missing[/] (folder deleted/moved)",
        "ko": "[red]Missing[/] (폴더 삭제/이동됨)",
        "zh": "[red]缺失[/]（文件夹已删除/移动）",
    },
    "proj.sessions_hint": {
        "en": "[dim]To delete sessions, expand the project and select individual sessions.[/]",
        "ko": "[dim]세션을 삭제하려면 프로젝트를 펼쳐서 개별 세션을 선택하세요.[/]",
        "zh": "[dim]要删除会话，请展开项目并选择单个会话。[/]",
    },
    "proj.no_sessions_hint": {
        "en": "[dim]No sessions. You can remove this from config.[/]",
        "ko": "[dim]세션이 없으므로 설정에서 제거할 수 있습니다.[/]",
        "zh": "[dim]无会话，可从配置中移除此项目。[/]",
    },
    "proj.confirm_trash_session": {
        "en": "Delete this session?\n\nSession: {sid}\n\n[bold]Only this 1 session will be deleted.[/]\n[dim]Moved to trash, recoverable[/]",
        "ko": "이 세션을 삭제하시겠습니까?\n\nSession: {sid}\n\n[bold]이 세션 1개만 삭제됩니다.[/]\n[dim]휴지통으로 이동되며 복구 가능합니다[/]",
        "zh": "确认删除此会话？\n\n会话: {sid}\n\n[bold]仅此 1 个会话将被删除。[/]\n[dim]移至回收站，可恢复[/]",
    },
    "proj.confirm_remove_config": {
        "en": "Remove project from config?\n\nPath: {path}\n\n[dim]No sessions. Only removes from .claude.json.[/]",
        "ko": "설정에서 프로젝트를 제거하시겠습니까?\n\nPath: {path}\n\n[dim]세션이 없는 프로젝트입니다.\n.claude.json 목록에서만 제거됩니다.[/]",
        "zh": "从配置中移除项目？\n\n路径: {path}\n\n[dim]无会话，仅从 .claude.json 中移除。[/]",
    },
    "proj.trash_ok": {"en": "Session deleted: {sid}", "ko": "세션 삭제 완료: {sid}", "zh": "会话已删除: {sid}"},
    "proj.trash_fail": {"en": "Delete failed", "ko": "삭제 실패", "zh": "删除失败"},
    "proj.config_removed": {"en": "Removed from config: {path}", "ko": "설정에서 제거됨: {path}", "zh": "已从配置移除: {path}"},
    "proj.config_fail": {"en": "Remove failed", "ko": "제거 실패", "zh": "移除失败"},
    "proj.no_dir_info": {"en": "No project directory info", "ko": "프로젝트 디렉토리 정보 없음", "zh": "无项目目录信息"},
    "proj.no_messages": {"en": "[dim]No conversation messages found[/]", "ko": "[dim]대화 메시지 없음[/]", "zh": "[dim]未找到对话消息[/]"},
    "proj.btn_trash_orphaned": {"en": "Trash Orphaned Sessions ({count})", "ko": "Orphaned 세션 삭제 ({count})", "zh": "清理孤立会话 ({count})"},
    "proj.confirm_trash_orphaned": {
        "en": "Delete all orphaned session directories?\n\n{count} dirs with no matching project.\n[dim]Moved to trash, recoverable[/]",
        "ko": "Orphaned 세션 디렉토리를 모두 삭제?\n\n매칭 프로젝트 없는 {count}개.\n[dim]휴지통으로 이동, 복구 가능[/]",
        "zh": "删除所有孤立会话目录？\n\n{count} 个无匹配项目的目录。\n[dim]移至回收站，可恢复[/]",
    },
    # ── File History ── detail panel status descriptions
    "fh.status_orphaned_desc": {
        "en": (
            "[yellow bold]Orphaned[/]\n"
            "[dim]Session deleted, no matching project.\n"
            "Safe to delete.[/]"
        ),
        "ko": (
            "[yellow bold]Orphaned[/]\n"
            "[dim]세션이 삭제되어 매칭되지 않습니다.\n"
            "안전하게 삭제 가능합니다.[/]"
        ),
        "zh": (
            "[yellow bold]已孤立[/]\n"
            "[dim]会话已删除，无匹配项目。\n"
            "可安全删除。[/]"
        ),
    },
    "fh.status_active_desc": {
        "en": (
            "[green bold]Active[/]\n"
            "[dim]Connected to a current project.\n"
            "Deleting will disable file rollback for this project.[/]"
        ),
        "ko": (
            "[green bold]Active[/]\n"
            "[dim]현재 프로젝트와 연결되어 있습니다.\n"
            "삭제 시 해당 프로젝트의 파일 되돌리기 기능을 사용할 수 없습니다.[/]"
        ),
        "zh": (
            "[green bold]活跃[/]\n"
            "[dim]与当前项目关联。\n"
            "删除后将无法对该项目使用文件回滚功能。[/]"
        ),
    },
    # ── File History ──
    "fh.info": {
        "en": (
            "[bold]File History[/] - Version history/snapshots of files edited by Claude\n"
            "[dim]Stored in ~/.claude/file-history/. Used for file rollback; old entries can be cleaned.\n"
            "[yellow]Orphaned[/]=no matching project found[/]"
        ),
        "ko": (
            "[bold]File History[/] - Claude가 편집한 파일의 버전 히스토리/스냅샷\n"
            "[dim]~/.claude/file-history/ 에 저장됩니다. 파일 되돌리기용이므로 오래된 것은 정리해도 됩니다.\n"
            "[yellow]Orphaned[/]=프로젝트가 삭제/이동되어 매칭되지 않는 히스토리[/]"
        ),
        "zh": (
            "[bold]文件历史[/] - Claude 编辑过的文件版本快照\n"
            "[dim]存储在 ~/.claude/file-history/，用于文件回滚，旧条目可清理。\n"
            "[yellow]孤立[/]=找不到匹配项目[/]"
        ),
    },
    "fh.select_hint": {
        "en": "Select a file history entry to see details",
        "ko": "파일 히스토리를 선택하면 상세 정보가 표시됩니다",
        "zh": "选择一个文件历史条目查看详情",
    },
    "fh.filter_placeholder": {
        "en": "Filter file history by project / session...",
        "ko": "프로젝트 / 세션으로 파일 히스토리 필터...",
        "zh": "按项目 / 会话筛选文件历史...",
    },
    "fh.sort_project": {"en": "Project", "ko": "프로젝트", "zh": "项目"},
    "fh.sort_status": {"en": "Status", "ko": "상태", "zh": "状态"},
    "fh.sort_session": {"en": "Session", "ko": "세션", "zh": "会话"},
    "fh.btn_sort": {"en": "Sort: {mode}", "ko": "정렬: {mode}", "zh": "排序: {mode}"},
    "fh.btn_trash": {"en": "Trash Selected", "ko": "선택 항목 삭제", "zh": "删除选中项"},
    "fh.confirm_trash": {
        "en": "Move file history to trash?\n\n{name}\n[dim]Moved to trash, recoverable[/]",
        "ko": "File history를 휴지통으로 이동?\n\n{name}\n[dim]휴지통으로 이동되며 복구 가능합니다[/]",
        "zh": "将文件历史移至回收站？\n\n{name}\n[dim]移至回收站，可恢复[/]",
    },
    "fh.btn_trash_orphaned": {"en": "Trash All Orphaned ({count})", "ko": "Orphaned 전체 삭제 ({count})", "zh": "清理所有孤立项 ({count})"},
    "fh.confirm_trash_orphaned": {
        "en": "Delete all orphaned file history?\n\n{count} orphaned entries.\n[dim]Moved to trash, recoverable[/]",
        "ko": "Orphaned 파일 히스토리를 모두 삭제?\n\n{count}개.\n[dim]휴지통으로 이동, 복구 가능[/]",
        "zh": "删除所有孤立文件历史？\n\n{count} 个孤立条目。\n[dim]移至回收站，可恢复[/]",
    },
    # ── Orphaned ──
    "orph.info": {
        "en": (
            "[bold]Orphaned[/] - Leftover data with no matching project in .claude.json\n"
            "[dim]Data remaining after projects were deleted/moved.\n"
            "[bold]Select an item[/] then press the button. Moved to trash, recoverable.[/]"
        ),
        "ko": (
            "[bold]Orphaned[/] - .claude.json에 매칭 프로젝트가 없는 잔여 데이터\n"
            "[dim]프로젝트를 삭제/이동한 뒤 남은 데이터입니다.\n"
            "[bold]삭제는 개별 항목 선택 후[/] 버튼을 눌러주세요. 휴지통으로 이동되며 복구 가능합니다.[/]"
        ),
        "zh": (
            "[bold]孤立数据[/] - .claude.json 中无匹配项目的残留数据\n"
            "[dim]项目删除/移动后遗留的数据。\n"
            "[bold]选择项目后[/]按按钮删除。移至回收站，可恢复。[/]"
        ),
    },
    "orph.select_first": {"en": "Select an item first", "ko": "삭제할 항목을 선택하세요", "zh": "请先选择一项"},
    "orph.session_header": {
        "en": "[bold yellow]Orphaned Session Dirs[/]  [dim](project dirs not in .claude.json, each may contain multiple sessions)[/]",
        "ko": "[bold yellow]Orphaned Session Dirs[/]  [dim](.claude.json에 없는 프로젝트 디렉토리, 각 디렉토리에 여러 세션 포함)[/]",
        "zh": "[bold yellow]孤立会话目录[/]  [dim]（.claude.json 中不存在的项目目录，每个可能包含多个会话）[/]",
    },
    "orph.fh_header": {
        "en": "[bold yellow]Orphaned File History[/]  [dim](file history without matching project)[/]",
        "ko": "[bold yellow]Orphaned File History[/]  [dim](프로젝트 없는 파일 버전 히스토리)[/]",
        "zh": "[bold yellow]孤立文件历史[/]  [dim]（没有匹配项目的文件历史）[/]",
    },
    "orph.debug_header": {
        "en": "[bold yellow]Orphaned Debug[/]  [dim](debug logs without session)[/]",
        "ko": "[bold yellow]Orphaned Debug[/]  [dim](세션 없는 디버그 로그)[/]",
        "zh": "[bold yellow]孤立调试日志[/]  [dim]（无关联会话的调试日志）[/]",
    },
    "orph.todo_header": {
        "en": "[bold yellow]Orphaned Todos[/]  [dim](todo memos without session)[/]",
        "ko": "[bold yellow]Orphaned Todos[/]  [dim](세션 없는 할일 메모)[/]",
        "zh": "[bold yellow]孤立待办[/]  [dim]（无关联会话的待办记录）[/]",
    },
    "orph.confirm_session": {
        "en": "Move this project directory to trash?\n\nPath: {path}\nFiles: {count}\n\n[bold yellow]All sessions in this directory will be deleted![/]\n[dim]Moved to trash, recoverable[/]",
        "ko": "이 프로젝트 디렉토리를 휴지통으로 이동?\n\nPath: {path}\n포함된 파일: {count}개\n\n[bold yellow]이 디렉토리의 모든 세션이 삭제됩니다![/]\n[dim]휴지통으로 이동되며 복구 가능합니다[/]",
        "zh": "将此项目目录移至回收站？\n\n路径: {path}\n文件数: {count}\n\n[bold yellow]此目录中的所有会话将被删除！[/]\n[dim]移至回收站，可恢复[/]",
    },
    "orph.confirm_fh": {
        "en": "Move file history to trash?\n\nDir: {name}\n[dim]Moved to trash, recoverable[/]",
        "ko": "File history를 휴지통으로 이동?\n\nDir: {name}\n[dim]휴지통으로 이동되며 복구 가능합니다[/]",
        "zh": "将文件历史移至回收站？\n\n目录: {name}\n[dim]移至回收站，可恢复[/]",
    },
    "orph.confirm_debug": {
        "en": "Move debug file to trash?\n\nFile: {name}\n[dim]Moved to trash, recoverable[/]",
        "ko": "Debug file을 휴지통으로 이동?\n\nFile: {name}\n[dim]휴지통으로 이동되며 복구 가능합니다[/]",
        "zh": "将调试文件移至回收站？\n\n文件: {name}\n[dim]移至回收站，可恢复[/]",
    },
    "orph.confirm_todo": {
        "en": "Move todo file to trash?\n\nFile: {name}\n[dim]Moved to trash, recoverable[/]",
        "ko": "Todo file을 휴지통으로 이동?\n\nFile: {name}\n[dim]휴지통으로 이동되며 복구 가능합니다[/]",
        "zh": "将待办文件移至回收站？\n\n文件: {name}\n[dim]移至回收站，可恢复[/]",
    },
    # ── Debug/Todos ──
    "dt.info": {
        "en": (
            "[bold]Debug / Todos[/] - Claude Code internal file management\n"
            "[dim]Debug: Internal debug logs created on errors (unnecessary except for bug reports)\n"
            "Todos: Internal task memos created during sessions (not user todos, unnecessary after session)\n"
            "[yellow]Orphaned[/]=session deleted → safe to delete\n"
            "Select an item to preview its content on the right.[/]"
        ),
        "ko": (
            "[bold]Debug / Todos[/] - Claude Code 내부 파일 관리\n"
            "[dim]Debug: Claude Code 오류 시 생성되는 [bold]내부 디버그 로그[/dim][dim] (버그 리포트 외 불필요)\n"
            "Todos: Claude가 세션 중 생성하는 [bold]내부 작업 메모[/dim][dim] (사용자 todo 아님, 세션 끝나면 불필요)\n"
            "[yellow]Orphaned[/]=해당 세션이 삭제됨 → 안전하게 삭제 가능\n"
            "항목을 선택하면 오른쪽에 내용 미리보기가 표시됩니다.[/]"
        ),
        "zh": (
            "[bold]调试 / 待办[/] - Claude Code 内部文件管理\n"
            "[dim]Debug: 报错时生成的内部调试日志（除 bug 报告外不需要）\n"
            "Todos: 会话期间生成的内部任务备忘（非用户待办，会话结束后无用）\n"
            "[yellow]孤立[/]=会话已删除 → 可安全删除\n"
            "选择条目可在右侧预览内容。[/]"
        ),
    },
    "dt.select_file": {"en": "Select a file to preview", "ko": "파일을 선택하세요", "zh": "选择文件以预览"},
    "dt.filter_placeholder": {
        "en": "Filter debug / todo by file or project...",
        "ko": "파일 또는 프로젝트로 디버그 / Todo 필터...",
        "zh": "按文件或项目筛选调试 / 待办...",
    },
    "dt.sort_project": {"en": "Project", "ko": "프로젝트", "zh": "项目"},
    "dt.sort_size": {"en": "Size", "ko": "크기", "zh": "大小"},
    "dt.sort_status": {"en": "Status", "ko": "상태", "zh": "状态"},
    "dt.btn_sort": {"en": "Sort: {mode}", "ko": "정렬: {mode}", "zh": "排序: {mode}"},
    "dt.btn_trash_debug": {"en": "Trash Selected Debug", "ko": "선택 디버그 삭제", "zh": "删除选中调试"},
    "dt.btn_trash_todo": {"en": "Trash Selected Todo", "ko": "선택 Todo 삭제", "zh": "删除选中待办"},
    "dt.confirm_debug": {
        "en": "Move debug file to trash?\n\nFile: {name}\n[dim]Moved to trash, recoverable[/]",
        "ko": "Debug file을 휴지통으로 이동?\n\nFile: {name}\n[dim]휴지통으로 이동되며 복구 가능합니다[/]",
        "zh": "将调试文件移至回收站？\n\n文件: {name}\n[dim]移至回收站，可恢复[/]",
    },
    "dt.confirm_todo": {
        "en": "Move todo file to trash?\n\nFile: {name}\n[dim]Moved to trash, recoverable[/]",
        "ko": "Todo file을 휴지통으로 이동?\n\nFile: {name}\n[dim]휴지통으로 이동되며 복구 가능합니다[/]",
        "zh": "将待办文件移至回收站？\n\n文件: {name}\n[dim]移至回收站，可恢复[/]",
    },
    "dt.empty_file": {
        "en": "(Empty file - no content)\nSafe to delete.",
        "ko": "(빈 파일 - 내용 없음)\n안전하게 삭제 가능합니다.",
        "zh": "（空文件 - 无内容）\n可安全删除。",
    },
    "dt.none": {"en": "(none)", "ko": "(없음)", "zh": "（无）"},
    "dt.btn_prune_debug": {"en": "Prune Empty ({count})", "ko": "빈 파일 정리 ({count})", "zh": "清理空文件 ({count})"},
    "dt.btn_prune_todo": {"en": "Prune Empty ({count})", "ko": "빈 파일 정리 ({count})", "zh": "清理空文件 ({count})"},
    "dt.confirm_prune_debug": {
        "en": "Delete all empty debug files?\n\n{count} empty files found.\n[dim]Moved to trash, recoverable[/]",
        "ko": "빈 디버그 파일을 모두 삭제하시겠습니까?\n\n{count}개의 빈 파일.\n[dim]휴지통으로 이동, 복구 가능[/]",
        "zh": "删除所有空调试文件？\n\n找到 {count} 个空文件。\n[dim]移至回收站，可恢复[/]",
    },
    "dt.confirm_prune_todo": {
        "en": "Delete all empty todo files?\n\n{count} empty files found.\n[dim]Moved to trash, recoverable[/]",
        "ko": "빈 Todo 파일을 모두 삭제하시겠습니까?\n\n{count}개의 빈 파일.\n[dim]휴지통으로 이동, 복구 가능[/]",
        "zh": "删除所有空待办文件？\n\n找到 {count} 个空文件。\n[dim]移至回收站，可恢复[/]",
    },
    "dt.prune_ok": {"en": "Pruned {ok} empty files", "ko": "빈 파일 {ok}개 정리 완료", "zh": "已清理 {ok} 个空文件"},
    "dt.btn_trash_orphaned_debug": {"en": "Trash Orphaned ({count})", "ko": "Orphaned 삭제 ({count})", "zh": "清理孤立项 ({count})"},
    "dt.btn_trash_orphaned_todo": {"en": "Trash Orphaned ({count})", "ko": "Orphaned 삭제 ({count})", "zh": "清理孤立项 ({count})"},
    "dt.confirm_trash_orphaned_debug": {
        "en": "Delete all orphaned debug files?\n\n{count} orphaned files.\n[dim]Moved to trash, recoverable[/]",
        "ko": "Orphaned 디버그 파일 모두 삭제?\n\n{count}개.\n[dim]휴지통으로 이동, 복구 가능[/]",
        "zh": "删除所有孤立调试文件？\n\n{count} 个孤立文件。\n[dim]移至回收站，可恢复[/]",
    },
    "dt.confirm_trash_orphaned_todo": {
        "en": "Delete all orphaned todo files?\n\n{count} orphaned files.\n[dim]Moved to trash, recoverable[/]",
        "ko": "Orphaned Todo 파일 모두 삭제?\n\n{count}개.\n[dim]휴지통으로 이동, 복구 가능[/]",
        "zh": "删除所有孤立待办文件？\n\n{count} 个孤立文件。\n[dim]移至回收站，可恢复[/]",
    },
    # ── Migrate ──
    "mig.info": {
        "en": (
            "[bold]Migrate[/] - Session migration (copy-based, keeps originals)\n"
            "[dim]Select source project on the left, target on the right.\n"
            "Session files and memory are copied from source to target.[/]"
        ),
        "ko": (
            "[bold]Migrate[/] - 세션 마이그레이션 (복사 기반, 원본 유지)\n"
            "[dim]왼쪽에서 소스 프로젝트, 오른쪽에서 대상 프로젝트를 선택하세요.\n"
            "세션 파일과 메모리가 소스에서 대상으로 복사됩니다.[/]"
        ),
        "zh": (
            "[bold]迁移[/] - 会话迁移（基于复制，保留原文件）\n"
            "[dim]左侧选择源项目，右侧选择目标项目。\n"
            "会话文件和记忆将从源复制到目标。[/]"
        ),
    },
    "mig.source_title": {
        "en": "[bold cyan]Source[/] (original to copy) [dim]- only projects with sessions[/]",
        "ko": "[bold cyan]Source[/] (복사할 원본) [dim]- 세션이 있는 프로젝트만 표시[/]",
        "zh": "[bold cyan]源[/]（要复制的原文件）[dim]- 仅显示有会话的项目[/]",
    },
    "mig.target_title": {"en": "[bold green]Target[/] (destination)", "ko": "[bold green]Target[/] (복사할 대상)", "zh": "[bold green]目标[/]（复制目的地）"},
    "mig.not_selected": {"en": "[dim]Not selected[/]", "ko": "[dim]선택되지 않음[/]", "zh": "[dim]未选择[/]"},
    "mig.append": {"en": "Append (keep existing, skip duplicates)", "ko": "Append (기존 유지, 중복 스킵)", "zh": "追加（保留已有，跳过重复）"},
    "mig.overwrite": {"en": "Overwrite (delete existing, overwrite)", "ko": "Overwrite (기존 삭제 후 덮어쓰기)", "zh": "覆盖（删除已有后覆盖）"},
    "mig.select_source": {"en": "Select source project on the left", "ko": "왼쪽에서 소스 프로젝트를 선택하세요", "zh": "请在左侧选择源项目"},
    "mig.select_target": {"en": "Select target project on the right", "ko": "오른쪽에서 대상 프로젝트를 선택하세요", "zh": "请在右侧选择目标项目"},
    "mig.same_error": {"en": "Source and target are the same", "ko": "소스와 대상이 같습니다", "zh": "源和目标相同"},
    "mig.no_sessions_selected": {"en": "No sessions selected", "ko": "선택된 세션이 없습니다", "zh": "未选择任何会话"},
    "mig.confirm": {
        "en": "Migrate sessions?\n\nSource: {src}\nTarget: {tgt}\nMode: {mode}\n\n[dim]Session files will be copied. Originals are kept.[/]",
        "ko": "Migrate sessions?\n\nSource: {src}\nTarget: {tgt}\nMode: {mode}\n\n[dim]세션 파일이 복사됩니다. 원본은 유지됩니다.[/]",
        "zh": "确认迁移会话？\n\n源: {src}\n目标: {tgt}\n模式: {mode}\n\n[dim]会话文件将被复制，原文件保留。[/]",
    },
    "mig.complete": {"en": "Migration complete!", "ko": "마이그레이션 완료!", "zh": "迁移完成！"},
    "mig.failed": {"en": "Migration failed", "ko": "마이그레이션 실패", "zh": "迁移失败"},
    # ── Backups ──
    "bak.info": {
        "en": (
            "[bold]Backups[/] - Create, restore, and export/import backups\n"
            "[dim]Stored in ~/.cc-tui/backups/. SPACE=multi-select, Export as .tar.gz for server migration.[/]"
        ),
        "ko": (
            "[bold]Backups[/] - 백업 생성, 복원, 내보내기/가져오기\n"
            "[dim]~/.cc-tui/backups/ 에 저장됩니다. SPACE=다중 선택, 서버 이동 시 .tar.gz로 내보내기/가져오기 가능.[/]"
        ),
        "zh": (
            "[bold]备份[/] - 创建、恢复、导出/导入备份\n"
            "[dim]存储在 ~/.cc-tui/backups/。空格=多选，可导出为 .tar.gz 用于服务器迁移。[/]"
        ),
    },
    "bak.btn_config": {"en": "Config", "ko": "Config", "zh": "配置"},
    "bak.btn_full": {"en": "Full", "ko": "Full", "zh": "完整"},
    "bak.btn_settings": {"en": "Settings", "ko": "Settings", "zh": "设置"},
    "bak.btn_plugins": {"en": "Plugins", "ko": "Plugins", "zh": "插件"},
    "bak.btn_sessions": {"en": "Sessions", "ko": "Sessions", "zh": "会话"},
    "bak.btn_restore": {"en": "Restore", "ko": "복원", "zh": "恢复"},
    "bak.btn_delete": {"en": "Delete", "ko": "삭제", "zh": "删除"},
    "bak.btn_export": {"en": "Export .tar.gz", "ko": "내보내기 .tar.gz", "zh": "导出 .tar.gz"},
    "bak.btn_import": {"en": "Import .tar.gz", "ko": "가져오기 .tar.gz", "zh": "导入 .tar.gz"},
    "bak.filter_placeholder": {
        "en": "Filter backups / recovery snapshots...",
        "ko": "백업 / 복구 스냅샷 필터...",
        "zh": "筛选备份 / 恢复快照...",
    },
    "bak.sort_newest": {"en": "Newest", "ko": "최신순", "zh": "最新"},
    "bak.sort_largest": {"en": "Largest", "ko": "크기순", "zh": "最大"},
    "bak.sort_type": {"en": "Type", "ko": "유형", "zh": "类型"},
    "bak.btn_sort": {"en": "Sort: {mode}", "ko": "정렬: {mode}", "zh": "排序: {mode}"},
    "bak.recovery_title": {"en": "Recovery Snapshots", "ko": "복구 스냅샷", "zh": "恢复快照"},
    "bak.recovery_info": {
        "en": "[dim]Created automatically before app-managed deletes. Restore to the original path or overwrite the current path.[/]",
        "ko": "[dim]앱에서 삭제하기 전에 자동 생성됩니다. 원래 경로로 복원하거나 현재 경로를 덮어쓸 수 있습니다.[/]",
        "zh": "[dim]应用执行删除前自动创建。可恢复到原始路径或覆盖当前路径。[/]",
    },
    "bak.recovery_none": {"en": "(no recovery snapshots)", "ko": "(복구 스냅샷 없음)", "zh": "（无恢复快照）"},
    "bak.recovery_status_ready": {"en": "Ready to restore", "ko": "복원 가능", "zh": "可恢复"},
    "bak.recovery_status_exists": {"en": "Original path exists", "ko": "원래 경로가 이미 존재", "zh": "原路径已存在"},
    "bak.btn_recovery_restore": {"en": "Restore Snapshot", "ko": "스냅샷 복원", "zh": "恢复快照"},
    "bak.btn_recovery_overwrite": {"en": "Overwrite Restore", "ko": "덮어쓰기 복원", "zh": "覆盖恢复"},
    "bak.btn_recovery_delete": {"en": "Delete Snapshot", "ko": "스냅샷 삭제", "zh": "删除快照"},
    "bak.confirm_recovery_restore": {
        "en": "Restore recovery snapshot '{name}'?\n\nOriginal path:\n{path}",
        "ko": "복구 스냅샷 '{name}'을(를) 복원하시겠습니까?\n\n원래 경로:\n{path}",
        "zh": "恢复快照 '{name}'？\n\n原始路径:\n{path}",
    },
    "bak.confirm_recovery_overwrite": {
        "en": "Restore '{name}' and overwrite the current path if it exists?\n\nCurrent data at the original path will be moved to trash first.",
        "ko": "'{name}'을(를) 복원하고 현재 경로가 있으면 덮어쓰시겠습니까?\n\n현재 경로의 데이터는 먼저 휴지통으로 이동됩니다.",
        "zh": "恢复 '{name}' 并覆盖当前路径（如存在）？\n\n原始路径上的当前数据将先移至回收站。",
    },
    "bak.recovery_restored": {"en": "Recovered: {path}", "ko": "복구 완료: {path}", "zh": "已恢复: {path}"},
    "bak.recovery_restore_failed": {"en": "Recovery restore failed: {reason}", "ko": "복구 실패: {reason}", "zh": "恢复失败: {reason}"},
    "bak.confirm_recovery_delete": {
        "en": "Delete recovery snapshot '{name}'?",
        "ko": "복구 스냅샷 '{name}'을(를) 삭제하시겠습니까?",
        "zh": "删除恢复快照 '{name}'？",
    },
    "bak.recovery_deleted": {"en": "Deleted recovery snapshot: {name}", "ko": "복구 스냅샷 삭제: {name}", "zh": "已删除恢复快照: {name}"},
    "bak.recovery_delete_failed": {"en": "Failed to delete recovery snapshot", "ko": "복구 스냅샷 삭제 실패", "zh": "删除恢复快照失败"},
    "bak.confirm_full": {
        "en": "Create a full backup of .claude directory?\nThis may take a moment.",
        "ko": ".claude 디렉토리 전체 백업을 생성하시겠습니까?\n시간이 다소 걸릴 수 있습니다.",
        "zh": "创建 .claude 目录完整备份？\n可能需要一些时间。",
    },
    "bak.confirm_settings": {
        "en": "Create settings backup?\n(settings.json, settings.local.json, keybindings.json)",
        "ko": "설정 백업을 생성하시겠습니까?\n(settings.json, settings.local.json, keybindings.json)",
        "zh": "创建设置备份？\n(settings.json, settings.local.json, keybindings.json)",
    },
    "bak.confirm_plugins": {
        "en": "Create plugins backup?\n(plugins/ and skills/ directories)\nThis may take a moment.",
        "ko": "플러그인 백업을 생성하시겠습니까?\n(plugins/, skills/ 디렉토리)\n시간이 다소 걸릴 수 있습니다.",
        "zh": "创建插件备份？\n(plugins/ 和 skills/ 目录)\n可能需要一些时间。",
    },
    "bak.confirm_sessions": {
        "en": "Create sessions backup?\n(projects/ directory - all session data)\nThis may take a moment.",
        "ko": "세션 백업을 생성하시겠습니까?\n(projects/ 디렉토리 - 전체 세션 데이터)\n시간이 다소 걸릴 수 있습니다.",
        "zh": "创建会话备份？\n(projects/ 目录 - 全部会话数据)\n可能需要一些时间。",
    },
    "bak.confirm_restore": {
        "en": "Restore backup '{name}'?\nCurrent data will be backed up first.",
        "ko": "백업 '{name}'을(를) 복원하시겠습니까?\n현재 데이터가 먼저 백업됩니다.",
        "zh": "恢复备份 '{name}'？\n当前数据将先被备份。",
    },
    "bak.confirm_delete": {"en": "Delete backup '{name}'?", "ko": "백업 '{name}'을(를) 삭제하시겠습니까?", "zh": "删除备份 '{name}'？"},
    "bak.confirm_bulk_delete": {
        "en": "Delete {count} selected backups?",
        "ko": "선택한 {count}개 백업을 삭제하시겠습니까?",
        "zh": "确认删除选中的 {count} 个备份？",
    },
    "bak.symlink_warning": {
        "en": "Restored with warnings:\n{count} symlink(s) have broken targets.\nThese plugins/skills may not work:\n{items}",
        "ko": "복원 완료 (경고):\n{count}개 symlink의 대상이 존재하지 않습니다.\n해당 플러그인/스킬이 동작하지 않을 수 있습니다:\n{items}",
        "zh": "恢复完成（有警告）:\n{count} 个符号链接目标已损坏。\n以下插件/技能可能无法正常工作:\n{items}",
    },
    # Common
    "common.trashed": {"en": "Trashed: {name}", "ko": "삭제됨: {name}", "zh": "已删除: {name}"},
    "common.failed": {"en": "Failed", "ko": "실패", "zh": "失败"},
    "common.active": {"en": "[green]Active[/]", "ko": "[green]Active[/]", "zh": "[green]活跃[/]"},
    "common.orphaned": {"en": "[yellow]Orphaned[/]", "ko": "[yellow]Orphaned[/]", "zh": "[yellow]已孤立[/]"},
    "common.trash_bulk_ok": {"en": "Deleted {ok} items ({fail} failed)", "ko": "{ok}개 삭제 완료 ({fail}개 실패)", "zh": "已删除 {ok} 项（{fail} 项失败）"},
    "common.no_items": {"en": "No items to delete", "ko": "삭제할 항목 없음", "zh": "没有可删除的项目"},
    "bak.config_created": {"en": "Config backup created: {path}", "ko": "Config 백업 생성: {path}", "zh": "配置备份已创建: {path}"},
    "bak.settings_created": {"en": "Settings backup created: {path}", "ko": "Settings 백업 생성: {path}", "zh": "设置备份已创建: {path}"},
    "bak.plugins_creating": {"en": "Creating plugins backup...", "ko": "Plugins 백업 생성 중...", "zh": "正在创建插件备份..."},
    "bak.plugins_created": {"en": "Plugins backup created: {path}", "ko": "Plugins 백업 생성: {path}", "zh": "插件备份已创建: {path}"},
    "bak.sessions_creating": {"en": "Creating sessions backup...", "ko": "Sessions 백업 생성 중...", "zh": "正在创建会话备份..."},
    "bak.sessions_created": {"en": "Sessions backup created: {path}", "ko": "Sessions 백업 생성: {path}", "zh": "会话备份已创建: {path}"},
    "bak.backup_failed": {"en": "Failed to create backup", "ko": "백업 생성 실패", "zh": "创建备份失败"},
    "bak.full_creating": {"en": "Creating full backup...", "ko": "전체 백업 생성 중...", "zh": "正在创建完整备份..."},
    "bak.full_created": {"en": "Full backup created: {path}", "ko": "Full 백업 생성: {path}", "zh": "完整备份已创建: {path}"},
    "bak.restored": {"en": "Restored: {name}", "ko": "복원 완료: {name}", "zh": "已恢复: {name}"},
    "bak.restore_failed": {"en": "Restore failed", "ko": "복원 실패", "zh": "恢复失败"},
    "bak.deleted": {"en": "Deleted: {name}", "ko": "삭제 완료: {name}", "zh": "已删除: {name}"},
    "bak.delete_failed": {"en": "Delete failed", "ko": "삭제 실패", "zh": "删除失败"},
    "bak.bulk_deleted": {"en": "Deleted {ok} backups ({fail} failed)", "ko": "{ok}개 백업 삭제 ({fail}개 실패)", "zh": "已删除 {ok} 个备份（{fail} 个失败）"},
    "bak.exported": {"en": "Exported: {path}", "ko": "내보내기 완료: {path}", "zh": "已导出: {path}"},
    "bak.export_failed": {"en": "Export failed", "ko": "내보내기 실패", "zh": "导出失败"},
    "bak.imported": {"en": "Imported: {name}", "ko": "가져오기 완료: {name}", "zh": "已导入: {name}"},
    "bak.import_failed": {"en": "Import failed", "ko": "가져오기 실패", "zh": "导入失败"},
    "bak.no_source": {"en": "Nothing to backup (source not found)", "ko": "백업할 대상이 없습니다 (소스 없음)", "zh": "没有可备份的内容（找不到源）"},
    # ── Keyboard shortcuts ──
    "key.quit": {"en": "Quit", "ko": "종료", "zh": "退出"},
    "key.refresh": {"en": "Refresh", "ko": "새로고침", "zh": "刷新"},
    "key.select": {"en": "Select", "ko": "선택", "zh": "选择"},
    "key.delete": {"en": "Delete", "ko": "삭제", "zh": "删除"},
    "key.trash_session": {"en": "Del Session", "ko": "세션 삭제", "zh": "删会话"},
    "key.trash_orphaned": {"en": "Del Orphaned", "ko": "Orphaned 삭제", "zh": "删孤立"},
    "key.remove_config": {"en": "Remove Cfg", "ko": "설정 제거", "zh": "删配置"},
    "key.config_backup": {"en": "Cfg Bkp", "ko": "Config 백업", "zh": "配置备份"},
    "key.full_backup": {"en": "Full Bkp", "ko": "Full 백업", "zh": "完整备份"},
    "key.settings_backup": {"en": "Set Bkp", "ko": "Settings 백업", "zh": "设置备份"},
    "key.plugins_backup": {"en": "Plugin Bkp", "ko": "Plugins 백업", "zh": "插件备份"},
    "key.sessions_backup": {"en": "Sess Bkp", "ko": "Sessions 백업", "zh": "会话备份"},
    "key.restore": {"en": "Restore", "ko": "복원", "zh": "恢复"},
    "key.export": {"en": "Export", "ko": "내보내기", "zh": "导出"},
    "key.import": {"en": "Import", "ko": "가져오기", "zh": "导入"},
    "key.yes": {"en": "Yes", "ko": "예", "zh": "确认"},
    "key.no": {"en": "No", "ko": "아니오", "zh": "取消"},
    "key.open_project": {"en": "Open Project", "ko": "프로젝트 열기", "zh": "打开项目"},
    "key.toggle": {"en": "Toggle", "ko": "선택", "zh": "切换"},
    "key.prune_empty": {"en": "Prune", "ko": "정리", "zh": "清理"},
}


# Maps binding English descriptions → translation keys
_BINDING_KEY_MAP: dict[str, str] = {
    "Quit": "key.quit",
    "Refresh": "key.refresh",
    "Dashboard": "tab.dashboard",
    "Projects": "tab.projects",
    "File History": "tab.file_history",
    "Debug/Todos": "tab.debug_todos",
    "Migrate": "tab.migrate",
    "Backups": "tab.backups",
    "Select": "key.select",
    "Trash": "key.delete",
    "Delete": "key.delete",
    "Trash Session": "key.trash_session",
    "Trash Orphaned": "key.trash_orphaned",
    "Remove Config": "key.remove_config",
    "Config Backup": "key.config_backup",
    "Full Backup": "key.full_backup",
    "Settings Backup": "key.settings_backup",
    "Plugins Backup": "key.plugins_backup",
    "Sessions Backup": "key.sessions_backup",
    "Restore": "key.restore",
    "Export": "key.export",
    "Import": "key.import",
    "Yes": "key.yes",
    "No": "key.no",
    "Cancel": "key.no",
    "Toggle": "key.toggle",
    "Open Project": "key.open_project",
    "Prune Empty": "key.prune_empty",
    "Daily": "dash.loading_period",
    "Weekly": "dash.loading_period",
    "Monthly": "dash.loading_period",
}


def translate_bindings(bindings: list) -> None:
    """Translate all binding descriptions to the current language in-place."""
    from textual.binding import Binding
    for i, b in enumerate(bindings):
        if isinstance(b, tuple):
            key, action, desc = b
            new_desc = t(_BINDING_KEY_MAP.get(desc, desc))
            bindings[i] = Binding(key, action, new_desc)
        else:
            key = _BINDING_KEY_MAP.get(b.description)
            if key:
                bindings[i] = Binding(
                    b.key, b.action, t(key),
                    show=b.show, key_display=b.key_display,
                    priority=b.priority, tooltip=b.tooltip,
                    id=b.id, system=b.system, group=b.group,
                )


def set_lang(lang: str) -> None:
    """Set the current language. Falls back to 'en' if unsupported."""
    global _current_lang
    _current_lang = lang if lang in ("en", "ko", "zh") else "en"


def get_lang() -> str:
    return _current_lang


def t(key: str, **kwargs) -> str:
    """Get translated string. Supports {placeholder} formatting."""
    entry = TRANSLATIONS.get(key)
    if not entry:
        return key
    text = entry.get(_current_lang, entry.get("en", key))
    if kwargs:
        text = text.format(**kwargs)
    return text


def init_lang(cli_lang: str | None = None) -> None:
    """Initialize language from CLI arg > env var > default (en)."""
    lang = cli_lang or os.environ.get("CC_TUI_LANG", "en")
    set_lang(lang)
