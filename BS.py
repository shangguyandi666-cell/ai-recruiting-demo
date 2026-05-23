# -*- coding: utf-8 -*-

import random
import time
from typing import Any, Dict, List

import streamlit as st


st.set_page_config(
    page_title="AI 求职招聘双边匹配系统",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)


DEMO_DATA: Dict[str, Any] = {
    "company_info": {
        "name": "星河智能科技",
        "industry": "AI 招聘 SaaS",
        "location": "上海",
        "hr_name": "周经理",
    },
    "job_seeker_resume": {
        "id": "candidate_001",
        "name": "张明轩",
        "years_experience": 3,
        "target_position": "Python 后端工程师",
        "expected_salary": "15k-20k",
        "availability": "两周内到岗",
        "overtime_preference": "可接受适量加班",
        "skills": ["Python", "Django", "MySQL", "Redis", "Docker", "Git"],
        "education": {
            "school": "南京理工大学",
            "degree": "本科",
            "major": "软件工程",
            "graduation_year": 2021,
        },
        "work_experience": [
            {
                "company": "杭州云启科技有限公司",
                "position": "Python 后端开发工程师",
                "period": "2023.03 - 至今",
                "description": [
                    "负责企业内部业务系统后端开发，使用 Django 构建订单、权限、消息通知等核心模块。",
                    "参与 MySQL 表结构设计与慢查询优化，将部分高频接口响应时间从 800ms 降低至 300ms 内。",
                    "使用 Redis 实现登录态缓存、热点数据缓存和简单分布式锁，提升系统并发处理能力。",
                    "配合运维完成 Docker 镜像构建与测试环境部署，规范 Git 分支协作流程。",
                ],
            },
            {
                "company": "上海微程信息技术有限公司",
                "position": "后端开发工程师",
                "period": "2021.07 - 2023.02",
                "description": [
                    "参与 SaaS 管理平台开发，负责客户管理、数据统计、文件上传等后端接口。",
                    "编写 RESTful API 文档，与前端协作完成多端数据联调。",
                    "维护线上 MySQL 数据库，处理常见数据修复、索引补充和接口异常排查。",
                    "参与代码评审和版本发布，熟悉 Git Flow 开发流程。",
                ],
            },
        ],
    },
    "jobs": [
        {
            "id": "job_python_backend",
            "title": "Python 后端工程师",
            "company": "星河智能科技",
            "salary": "16k-22k",
            "location": "上海",
            "required_skills": ["Python", "Django", "MySQL", "Redis", "Docker", "Git"],
            "description": "负责 AI 招聘平台后端服务开发，包括用户系统、岗位匹配、投递流程、企业管理后台等模块，要求具备 Django 项目经验和数据库优化能力。",
        },
        {
            "id": "job_devops",
            "title": "DevOps 工程师",
            "company": "云栈基础设施",
            "salary": "18k-25k",
            "location": "杭州",
            "required_skills": ["Docker", "Linux", "CI/CD", "Kubernetes", "Git", "Shell"],
            "description": "负责研发效能平台、自动化部署流水线、容器化环境维护和服务监控告警建设，要求熟悉 Docker、CI/CD 和 Linux 运维体系。",
        },
        {
            "id": "job_data_engineer",
            "title": "数据工程师",
            "company": "数澜数据科技",
            "salary": "17k-24k",
            "location": "南京",
            "required_skills": ["Python", "MySQL", "Spark", "Hive", "ETL", "Airflow"],
            "description": "负责招聘业务数据仓库建设、ETL 流程开发、数据质量校验和报表数据服务，要求具备数据处理、离线计算和任务调度经验。",
        },
        {
            "id": "job_fullstack",
            "title": "全栈开发",
            "company": "灵犀产品实验室",
            "salary": "14k-20k",
            "location": "苏州",
            "required_skills": ["Python", "Django", "Vue", "TypeScript", "MySQL", "Docker"],
            "description": "负责中后台产品从前端页面到后端接口的完整开发，要求能够独立完成需求拆解、接口设计、前端页面开发和部署上线。",
        },
    ],
    "resume_rewrite_cache": {
        "job_python_backend": "我拥有 3 年 Python 后端开发经验，熟练使用 Django、MySQL、Redis、Docker 和 Git，曾负责企业级业务系统的核心模块开发、数据库优化和缓存设计。过往项目中，我独立完成订单、权限、消息通知等模块建设，并通过索引优化和缓存策略提升接口性能，能够快速胜任 Python 后端工程师岗位。",
        "job_devops": "我具备 Python 后端开发背景，并在实际项目中参与 Docker 镜像构建、测试环境部署和 Git 分支协作流程规范。虽然我的主要方向是后端开发，但对容器化部署、服务发布和研发协作流程有实际参与经验，能够在 DevOps 岗位中承担应用交付、环境维护和研发效率提升相关工作。",
        "job_data_engineer": "我拥有 3 年 Python 与 MySQL 使用经验，熟悉业务数据建模、SQL 查询优化和接口数据处理。在过往项目中，我参与过数据统计、报表接口和数据库性能优化工作，能够将后端开发经验迁移到数据工程场景，支持 ETL 开发、数据清洗和业务数据服务建设。",
        "job_fullstack": "我具备扎实的 Python/Django 后端开发能力，熟悉 MySQL、Redis、Docker 和 Git，能够独立完成后端接口设计、业务逻辑开发和部署协作。虽然前端不是我的核心方向，但我有与前端密切联调 RESTful API 的经验，能够在全栈开发岗位中承担后端主力工作，并配合完成中后台产品交付。",
    },
    "dialog_templates": {
        "期望薪资": "我的期望薪资是 15k-20k，具体可以结合岗位职责、团队情况和整体薪酬结构进一步沟通。",
        "到岗时间": "我目前预计两周内可以到岗，如果流程推进较快，也可以尽量协调交接时间。",
        "加班": "我可以接受项目关键阶段或紧急需求下的适量加班，也会关注效率和长期节奏的平衡。",
        "离职原因": "主要是希望寻找技术成长空间更大、业务复杂度更高的后端开发岗位，也希望在 Python/Django 技术方向上继续深入。",
        "优势": "我的优势是后端基础扎实，熟悉 Python、Django、MySQL、Redis、Docker 和 Git，同时有完整业务模块开发、性能优化和跨团队协作经验，上手速度较快。",
    },
    "company_received_resumes": [
        {
            "id": "candidate_001",
            "name": "张明轩",
            "target_position": "Python 后端工程师",
            "years_experience": 3,
            "skills": ["Python", "Django", "MySQL", "Redis", "Docker", "Git"],
            "expected_salary": "15k-20k",
            "availability": "两周内到岗",
            "overtime_preference": "可接受适量加班",
            "status": "待筛选",
            "summary": "3 年 Python 后端经验，熟悉 Django、MySQL、Redis、Docker 和 Git，具备业务系统开发、性能优化和部署协作经验。",
        },
        {
            "id": "candidate_002",
            "name": "李思雨",
            "target_position": "后端开发工程师",
            "years_experience": 2,
            "skills": ["Python", "Flask", "PostgreSQL", "Git", "Linux"],
            "expected_salary": "13k-16k",
            "availability": "一个月内到岗",
            "overtime_preference": "可接受偶尔加班",
            "status": "待筛选",
            "summary": "2 年 Python Web 开发经验，熟悉 Flask、PostgreSQL 与 Linux 基础操作，参与过内容管理平台和数据接口开发。",
        },
        {
            "id": "candidate_003",
            "name": "王浩然",
            "target_position": "DevOps 工程师",
            "years_experience": 4,
            "skills": ["Docker", "Kubernetes", "Linux", "Shell", "Jenkins", "Git"],
            "expected_salary": "20k-26k",
            "availability": "两周内到岗",
            "overtime_preference": "可接受项目发布期加班",
            "status": "待筛选",
            "summary": "4 年 DevOps 与平台运维经验，熟悉容器化、CI/CD、Linux、Jenkins 和集群维护。",
        },
    ],
}


def init_session_state() -> None:
    defaults = {
        "app_active_role": "求职者端",
        "candidate_match_results": [],
        "candidate_selected_job": None,
        "candidate_optimized_text": "",
        "candidate_optimized_job_id": None,
        "candidate_application_submitted": False,
        "candidate_application_record": None,
        "candidate_chat_history": [],
        "candidate_step": 1,
        "employer_selected_job_id": None,
        "employer_chat_candidate": None,
        "employer_chat_candidate_id": None,
        "employer_chat_history": [],
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def get_job(job_id: str) -> Dict[str, Any]:
    return next(job for job in DEMO_DATA["jobs"] if job["id"] == job_id)


def reset_candidate_downstream_state() -> None:
    st.session_state.candidate_optimized_text = ""
    st.session_state.candidate_optimized_job_id = None
    st.session_state.candidate_application_submitted = False
    st.session_state.candidate_application_record = None
    st.session_state.candidate_chat_history = []


def build_original_resume_text() -> str:
    resume = DEMO_DATA["job_seeker_resume"]
    education = resume["education"]
    work_text = []

    for index, item in enumerate(resume["work_experience"], start=1):
        descriptions = "\n".join([f"   - {desc}" for desc in item["description"]])
        work_text.append(
            f"{index}. {item['company']}｜{item['position']}｜{item['period']}\n{descriptions}"
        )

    return (
        f"姓名：{resume['name']}\n"
        f"经验：{resume['years_experience']} 年\n"
        f"目标岗位：{resume['target_position']}\n"
        f"期望薪资：{resume['expected_salary']}\n"
        f"到岗时间：{resume['availability']}\n"
        f"加班意愿：{resume['overtime_preference']}\n"
        f"技能：{'、'.join(resume['skills'])}\n\n"
        f"教育背景：{education['school']} · {education['major']} · "
        f"{education['degree']} · {education['graduation_year']}\n\n"
        f"工作经历：\n{chr(10).join(work_text)}"
    )


def calculate_job_match(
    resume_skills: List[str], required_skills: List[str], with_random: bool = True
) -> Dict[str, Any]:
    resume_skill_set = set(resume_skills)
    required_skill_set = set(required_skills)
    matched_skills = sorted(resume_skill_set & required_skill_set)
    missing_skills = sorted(required_skill_set - resume_skill_set)

    if required_skill_set:
        score = len(matched_skills) / len(required_skill_set) * 100
    else:
        score = 0

    if with_random:
        score += random.uniform(-3, 3)

    score = round(max(0, min(100, score)), 1)

    if score >= 70:
        level = "高度匹配"
        badge = "🟢"
    elif score >= 40:
        level = "部分匹配"
        badge = "🟡"
    else:
        level = "低匹配"
        badge = "🔴"

    return {
        "match_score": score,
        "match_level": level,
        "level_badge": badge,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
    }


def render_sidebar() -> None:
    with st.sidebar:
        st.title("AI 求职招聘双边匹配系统")
        st.caption("纯本地模拟 · 无外部 API")

        st.session_state.app_active_role = st.radio(
            "选择角色",
            ["求职者端", "企业端"],
            index=["求职者端", "企业端"].index(st.session_state.app_active_role),
            key="app_role_radio",
        )

        st.divider()

        if st.session_state.app_active_role == "求职者端":
            resume = DEMO_DATA["job_seeker_resume"]
            st.subheader("我的简历")
            st.write(f"**姓名：**{resume['name']}")
            st.write(f"**经验：**{resume['years_experience']} 年")
            st.write(f"**目标：**{resume['target_position']}")
            st.write(f"**薪资：**{resume['expected_salary']}")
            st.write(f"**到岗：**{resume['availability']}")
            st.write(f"**技能：**{'、'.join(resume['skills'])}")

            st.divider()
            st.subheader("求职流程")
            steps = ["岗位匹配", "简历优化", "自动投递", "自动对话"]
            for index, step in enumerate(steps, start=1):
                marker = "👉" if st.session_state.candidate_step == index else "  "
                done = "✅" if st.session_state.candidate_step > index else "◻️"
                st.write(f"{marker} {done} {index}. {step}")
        else:
            company = DEMO_DATA["company_info"]
            st.subheader("企业信息")
            st.write(f"**企业：**{company['name']}")
            st.write(f"**行业：**{company['industry']}")
            st.write(f"**地点：**{company['location']}")
            st.write(f"**HR：**{company['hr_name']}")
            st.metric("当前发布岗位数", len(DEMO_DATA["jobs"]))


def render_job_matching_module() -> None:
    st.subheader("步骤一：智能岗位匹配")

    resume = DEMO_DATA["job_seeker_resume"]

    if st.button(
        "开始匹配",
        type="primary",
        use_container_width=True,
        key="candidate_start_match_button",
    ):
        with st.spinner("AI 正在分析简历技能与岗位要求，请稍候..."):
            time.sleep(1.5)

            results = []
            for job in DEMO_DATA["jobs"]:
                match_info = calculate_job_match(resume["skills"], job["required_skills"])
                results.append({**job, **match_info})

            st.session_state.candidate_match_results = sorted(
                results, key=lambda item: item["match_score"], reverse=True
            )
            st.session_state.candidate_step = max(st.session_state.candidate_step, 1)

    if not st.session_state.candidate_match_results:
        st.info("点击“开始匹配”，系统将基于技能命中情况生成岗位匹配结果。")
        return

    st.markdown("#### 匹配结果")

    for job in st.session_state.candidate_match_results:
        with st.container(border=True):
            info_col, score_col, action_col = st.columns([3, 1.4, 1.2])

            with info_col:
                st.markdown(f"### {job['title']}")
                st.write(f"**公司：**{job['company']}")
                st.write(f"**地点：**{job['location']} ｜ **薪资：**{job['salary']}")

            with score_col:
                st.metric(f"{job['level_badge']} {job['match_level']}", f"{job['match_score']}%")
                st.progress(int(job["match_score"]))

            with action_col:
                if st.button(
                    "选择此岗位",
                    key=f"candidate_select_job_{job['id']}",
                    use_container_width=True,
                ):
                    previous_job = st.session_state.candidate_selected_job
                    if not previous_job or previous_job["id"] != job["id"]:
                        reset_candidate_downstream_state()

                    st.session_state.candidate_selected_job = job
                    st.session_state.candidate_step = 2
                    st.success(f"已选择：{job['title']}")

            with st.expander("查看匹配详情"):
                detail_col_1, detail_col_2 = st.columns(2)
                with detail_col_1:
                    st.markdown("**已匹配技能**")
                    st.write("、".join(job["matched_skills"]) or "暂无")
                with detail_col_2:
                    st.markdown("**缺失技能**")
                    st.write("、".join(job["missing_skills"]) or "无明显缺失")

                st.markdown("**岗位描述**")
                st.write(job["description"])

    if st.session_state.candidate_selected_job:
        selected_job = st.session_state.candidate_selected_job
        st.info(f"当前已选择岗位：{selected_job['company']} - {selected_job['title']}")


def render_resume_optimization_module() -> None:
    selected_job = st.session_state.candidate_selected_job
    if not selected_job:
        return

    st.subheader("步骤二：AI 针对岗位优化简历")

    left_col, right_col = st.columns(2)

    with left_col:
        st.markdown("#### 原始简历摘要")
        st.text_area(
            "原始简历摘要",
            value=build_original_resume_text(),
            height=420,
            disabled=True,
            label_visibility="collapsed",
            key="candidate_original_resume_text_area",
        )

    with right_col:
        st.markdown(f"#### 面向岗位：{selected_job['title']}")
        already_optimized = (
            st.session_state.candidate_optimized_text
            and st.session_state.candidate_optimized_job_id == selected_job["id"]
        )

        if st.button(
            "一键 AI 优化",
            type="primary",
            disabled=bool(already_optimized),
            use_container_width=True,
            key="candidate_optimize_resume_button",
        ):
            cached_text = DEMO_DATA["resume_rewrite_cache"].get(
                selected_job["id"], "暂无该岗位的优化缓存文本。"
            )
            placeholder = st.empty()
            streamed_text = ""

            for char in cached_text:
                streamed_text += char
                placeholder.markdown(streamed_text)
                time.sleep(0.015)

            st.session_state.candidate_optimized_text = streamed_text
            st.session_state.candidate_optimized_job_id = selected_job["id"]
            st.session_state.candidate_step = 3
            st.success("AI 简历优化完成，已生成面向该岗位的优化版本。")

        if already_optimized:
            st.text_area(
                "AI 优化后简历",
                value=st.session_state.candidate_optimized_text,
                height=320,
                disabled=True,
                label_visibility="collapsed",
                key="candidate_optimized_resume_text_area",
            )
        else:
            st.info("点击“一键 AI 优化”后，将在此处生成针对当前岗位的优化简历。")


def render_auto_apply_module() -> None:
    if not st.session_state.candidate_optimized_text:
        return

    st.subheader("步骤三：自动投递")

    if st.button(
        "一键投递",
        type="primary",
        disabled=st.session_state.candidate_application_submitted,
        use_container_width=True,
        key="candidate_auto_apply_button",
    ):
        selected_job = st.session_state.candidate_selected_job
        resume = DEMO_DATA["job_seeker_resume"]

        with st.status("正在自动投递...", expanded=True) as status:
            st.write("生成定制简历 PDF")
            time.sleep(0.5)
            st.write("打开招聘页面")
            time.sleep(0.4)
            st.write("填写在线简历")
            time.sleep(0.3)
            st.write('点击"立即投递"')
            time.sleep(0.4)
            status.update(label="投递流程完成", state="complete", expanded=False)

        st.session_state.candidate_application_submitted = True
        st.session_state.candidate_step = 4
        st.session_state.candidate_application_record = {
            "candidate_id": resume["id"],
            "candidate_name": resume["name"],
            "job_id": selected_job["id"],
            "job_title": selected_job["title"],
            "company": selected_job["company"],
            "status": "已投递",
            "optimized_text": st.session_state.candidate_optimized_text,
        }
        st.success("投递成功！")

    if st.session_state.candidate_application_submitted:
        record = st.session_state.candidate_application_record
        st.info(f"已投递：{record['company']} - {record['job_title']}，状态：{record['status']}")


def render_candidate_auto_chat_module() -> None:
    if not st.session_state.candidate_application_submitted:
        return

    st.subheader("步骤四：AI 自动与面试官沟通")
    st.write("投递后 HR 可能发起对话，AI 根据预设自动回复。")

    question_map = {
        "你的期望薪资是多少？": "期望薪资",
        "什么时候能到岗？": "到岗时间",
        "能接受加班吗？": "加班",
    }

    columns = st.columns(3)
    clicked_question = None

    for col, question in zip(columns, question_map.keys()):
        with col:
            if st.button(
                question,
                use_container_width=True,
                key=f"candidate_chat_question_{question}",
            ):
                clicked_question = question

    if clicked_question:
        reply_key = question_map[clicked_question]
        ai_reply = DEMO_DATA["dialog_templates"].get(reply_key, "这个问题我会在面试中进一步沟通。")

        st.session_state.candidate_chat_history.append(
            {"role": "user", "content": clicked_question}
        )

        stream_placeholder = st.empty()
        streamed_reply = ""
        for char in ai_reply:
            streamed_reply += char
            stream_placeholder.markdown(streamed_reply)
            time.sleep(0.02)

        st.session_state.candidate_chat_history.append(
            {"role": "assistant", "content": streamed_reply}
        )

    st.markdown("#### 对话记录")

    if not st.session_state.candidate_chat_history:
        st.caption("暂无对话，点击上方按钮模拟 HR 提问。")

    for message in st.session_state.candidate_chat_history:
        avatar = "👩‍💼" if message["role"] == "user" else "🤖"
        with st.chat_message(message["role"], avatar=avatar):
            st.write(message["content"])

    if st.button("清空对话", use_container_width=True, key="candidate_clear_chat_button"):
        st.session_state.candidate_chat_history = []
        st.rerun()


def calculate_candidate_match(candidate: Dict[str, Any], job: Dict[str, Any]) -> Dict[str, Any]:
    return calculate_job_match(candidate["skills"], job["required_skills"], with_random=False)


def render_candidate_detail(candidate: Dict[str, Any]) -> None:
    st.write(f"**姓名：**{candidate['name']}")
    st.write(f"**目标岗位：**{candidate['target_position']}")
    st.write(f"**工作年限：**{candidate['years_experience']} 年")
    st.write(f"**期望薪资：**{candidate['expected_salary']}")
    st.write(f"**到岗时间：**{candidate['availability']}")
    st.write(f"**加班意愿：**{candidate['overtime_preference']}")
    st.write(f"**核心技能：**{'、'.join(candidate['skills'])}")

    if candidate["id"] == DEMO_DATA["job_seeker_resume"]["id"]:
        resume = DEMO_DATA["job_seeker_resume"]
        education = resume["education"]

        st.markdown("**教育背景**")
        st.write(
            f"{education['school']} · {education['major']} · "
            f"{education['degree']} · {education['graduation_year']}"
        )

        st.markdown("**工作经历**")
        for item in resume["work_experience"]:
            st.write(f"**{item['company']}｜{item['position']}｜{item['period']}**")
            for desc in item["description"]:
                st.write(f"- {desc}")
    else:
        st.markdown("**简历摘要**")
        st.write(candidate["summary"])


def render_employer_chat_module() -> None:
    candidate = st.session_state.employer_chat_candidate
    if not candidate:
        return

    st.divider()
    st.subheader(f"企业端对话｜{candidate['name']}")

    question_map = {
        "请问您的期望薪资是多少？": "期望薪资",
        "最快什么时候能到岗？": "到岗时间",
        "是否能接受加班？": "加班",
    }

    columns = st.columns(3)
    clicked_question = None

    for col, question in zip(columns, question_map.keys()):
        with col:
            if st.button(
                question,
                key=f"employer_chat_question_{candidate['id']}_{question}",
                use_container_width=True,
            ):
                clicked_question = question

    if clicked_question:
        reply_key = question_map[clicked_question]
        reply = DEMO_DATA["dialog_templates"].get(
            reply_key, "这个问题我会结合岗位情况认真考虑，并在面试中进一步沟通。"
        )

        st.session_state.employer_chat_history.append(
            {"role": "assistant", "content": clicked_question}
        )

        stream_placeholder = st.empty()
        streamed_reply = ""
        for char in reply:
            streamed_reply += char
            stream_placeholder.markdown(streamed_reply)
            time.sleep(0.02)

        st.session_state.employer_chat_history.append(
            {"role": "user", "content": streamed_reply}
        )

    st.markdown("#### 对话记录")

    if not st.session_state.employer_chat_history:
        st.caption("暂无对话，点击上方按钮模拟企业向候选人提问。")

    for message in st.session_state.employer_chat_history:
        if message["role"] == "assistant":
            with st.chat_message("assistant", avatar="👩‍💼"):
                st.write(message["content"])
        else:
            with st.chat_message("user", avatar="👨‍💻"):
                st.write(message["content"])

    if st.button(
        "清空企业端对话",
        key=f"employer_clear_chat_{candidate['id']}",
        use_container_width=True,
    ):
        st.session_state.employer_chat_history = []
        st.rerun()


def render_employer_page() -> None:
    st.title("企业端 — 智能简历筛选")

    st.markdown("### 当前发布岗位")

    for job in DEMO_DATA["jobs"]:
        with st.expander(f"{job['title']}｜{job['company']}｜{job['salary']}｜{job['location']}"):
            st.write(f"**岗位 ID：**{job['id']}")
            st.write(f"**公司：**{job['company']}")
            st.write(f"**地点：**{job['location']}")
            st.write(f"**薪资：**{job['salary']}")
            st.write(f"**要求技能：**{'、'.join(job['required_skills'])}")
            st.write(f"**岗位描述：**{job['description']}")

            if st.button(
                "查看匹配简历",
                key=f"employer_view_candidates_{job['id']}",
                type="primary",
            ):
                st.session_state.employer_selected_job_id = job["id"]
                st.session_state.employer_chat_candidate = None
                st.session_state.employer_chat_candidate_id = None
                st.session_state.employer_chat_history = []

    if not st.session_state.employer_selected_job_id:
        st.info("请选择一个岗位并点击“查看匹配简历”。")
        return

    selected_job = get_job(st.session_state.employer_selected_job_id)

    st.divider()
    st.markdown(f"### 匹配简历：{selected_job['title']}")

    candidates = []
    for candidate in DEMO_DATA["company_received_resumes"]:
        match_info = calculate_candidate_match(candidate, selected_job)
        candidates.append({**candidate, **match_info})

    candidates = sorted(candidates, key=lambda item: item["match_score"], reverse=True)

    for candidate in candidates:
        with st.container(border=True):
            left_col, middle_col, right_col = st.columns([2.5, 1.5, 1.2])

            with left_col:
                st.markdown(f"#### {candidate['name']}")
                st.write(f"**目标岗位：**{candidate['target_position']}")
                st.write(f"**经验：**{candidate['years_experience']} 年")
                st.write(f"**期望薪资：**{candidate['expected_salary']}")

            with middle_col:
                st.metric("匹配度", f"{candidate['match_score']}%")
                st.write(f"**关键技能：**{'、'.join(candidate['matched_skills']) or '暂无'}")

            with right_col:
                if st.button(
                    "发起对话",
                    key=f"employer_start_chat_{selected_job['id']}_{candidate['id']}",
                    use_container_width=True,
                ):
                    if st.session_state.employer_chat_candidate_id != candidate["id"]:
                        st.session_state.employer_chat_history = []

                    st.session_state.employer_chat_candidate = candidate
                    st.session_state.employer_chat_candidate_id = candidate["id"]
                    st.success(f"已向 {candidate['name']} 发起对话。")

            with st.expander("查看详情"):
                render_candidate_detail(candidate)
                st.markdown("**匹配分析**")
                st.write(f"已匹配技能：{'、'.join(candidate['matched_skills']) or '暂无'}")
                st.write(f"缺失技能：{'、'.join(candidate['missing_skills']) or '无明显缺失'}")

    render_employer_chat_module()


def render_candidate_page() -> None:
    st.title("求职者端 — AI 求职助手")
    render_job_matching_module()
    render_resume_optimization_module()
    render_auto_apply_module()
    render_candidate_auto_chat_module()


def render_footer() -> None:
    st.divider()
    st.caption("本 Demo 使用模拟数据，仅用于比赛演示")


def main() -> None:
    init_session_state()
    render_sidebar()

    if st.session_state.app_active_role == "求职者端":
        render_candidate_page()
    else:
        render_employer_page()

    render_footer()


if __name__ == "__main__":
    main()
