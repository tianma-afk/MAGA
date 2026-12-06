"""25 multi-aspect English/Chinese architecture scenarios for benchmark v2."""

VIRT = "chapter-4b0013e9c968"

# 25 multi-aspect scenarios -> 25 English + 25 Chinese scenario queries
# Each scenario combines 2-3 orthogonal architectural directions/aspects.
SCENARIOS = [
    {
        "concept": "sc01_campus_ticketing",
        "en": "A university event registration platform must absorb 3,000 students booking seats simultaneously without lag, automatically recover when an application node crashes, and let new notification channels be plugged in later without rewriting core booking code.",
        "zh": "校园活动抢票系统需要承受3000名学生同时抢座不卡顿，在某个应用节点宕机后能自动恢复对外服务，并且未来新增通知渠道时无需重写核心抢票代码。",
        "aspects": [
            {"name": "concurrency_caching", "slides": [("chapter-8", 29, 2), ("chapter-8", 30, 2), ("chapter-8", 32, 1)]},
            {"name": "fault_recovery", "slides": [("chapter-5", 24, 2), ("chapter-5", 25, 2), ("chapter-5", 31, 1)]},
            {"name": "decoupling_pubsub", "slides": [("chapter-7", 45, 2), ("chapter-7", 51, 2), ("chapter-7", 29, 1), ("chapter-13", 21, 1)]},
        ],
    },
    {
        "concept": "sc02_online_exam",
        "en": "An online university exam system must strictly verify student identities and prevent unauthorized grade tampering, revert corrupted database writes after a transient crash, and handle a sudden surge of submissions during the final two minutes.",
        "zh": "高校在线考试平台需要严格校验考生身份并防止越权篡改成绩，在突发故障导致数据库写入中断时回到一致状态，同时应对交卷前两分钟的瞬间高并发提交洪峰。",
        "aspects": [
            {"name": "auth_security", "slides": [("chapter-9", 29, 2), ("chapter-9", 30, 2), ("chapter-9", 32, 1)]},
            {"name": "rollback_recovery", "slides": [("chapter-5", 27, 2), ("chapter-5", 29, 2), ("chapter-5", 36, 1)]},
            {"name": "burst_load", "slides": [("chapter-8", 22, 2), ("chapter-8", 29, 2), (VIRT, 50, 1)]},
        ],
    },
    {
        "concept": "sc03_hospital_exchange",
        "en": "Regional hospitals need to exchange patient health records across heterogeneous systems so both data formats and clinical meanings stay consistent, locate partner services dynamically without hardcoding URLs, and protect sensitive records in transit.",
        "zh": "多家医院的异构信息系统需要共享电子病历，既要保证报文格式和医学语义一致，又要能动态定位合作医院接口而不写死地址，同时保护传输中的患者隐私数据不被窃取。",
        "aspects": [
            {"name": "interoperability", "slides": [("chapter-6", 2, 2), ("chapter-6", 3, 2), ("chapter-6", 40, 1)]},
            {"name": "service_discovery", "slides": [("chapter-6", 22, 2), ("chapter-6", 28, 2), ("chapter-6", 29, 1)]},
            {"name": "encryption_security", "slides": [("chapter-9", 32, 2), ("chapter-9", 31, 1), ("chapter-9", 33, 1)]},
        ],
    },
    {
        "concept": "sc04_ride_hailing",
        "en": "A ride-hailing dispatch backend must let active drivers register and be discovered dynamically, detect silent dispatch server failures within seconds through periodic health checks, and schedule urgent trip requests ahead of background jobs.",
        "zh": "网约车实时派单后台需要支持司机服务动态注册与发现，通过周期性存活检测在几秒内发现失联的调度节点，并对紧急打车请求进行高优先级任务调度。",
        "aspects": [
            {"name": "service_discovery", "slides": [("chapter-6", 22, 2), ("chapter-6", 28, 2), ("chapter-6", 17, 1), ("chapter-6", 18, 1)]},
            {"name": "fault_detection", "slides": [("chapter-5", 17, 2), ("chapter-5", 18, 2), ("chapter-5", 15, 1), ("chapter-5", 16, 1)]},
            {"name": "priority_scheduling", "slides": [("chapter-8", 23, 2), ("chapter-8", 33, 2), ("chapter-8", 43, 1)]},
        ],
    },
    {
        "concept": "sc05_payment_gateway",
        "en": "An e-commerce checkout service integrates Alipay, WeChat Pay, and Apple Pay; we want shared validation logic abstracted so adding new gateways requires minimal code edits, transient bank timeouts retried or rolled back safely, and payment messages checked against tampering.",
        "zh": "电商支付网关接入了多种支付渠道，希望抽离公共校验与日志逻辑以便低成本扩展新渠道，在银行接口临时超时时安全重试或回滚交易，并校验报文完整性防止中途篡改。",
        "aspects": [
            {"name": "abstract_common_modifiability", "slides": [("chapter-7", 34, 2), ("chapter-7", 37, 2), ("chapter-7", 29, 1), ("chapter-7", 41, 1)]},
            {"name": "retry_rollback_tx", "slides": [("chapter-5", 27, 2), ("chapter-5", 29, 2), ("chapter-5", 36, 1)]},
            {"name": "integrity_security", "slides": [("chapter-9", 27, 2), ("chapter-9", 32, 1)]},
        ],
    },
    {
        "concept": "sc06_iot_weather_alerts",
        "en": "A city-wide environmental monitoring network broadcasts alerts from thousands of sensors to mobile users without direct coupling between producers and consumers, reduces sensor data ingestion frequency under heavy load, and preserves critical disaster alerts if non-essential analytics fail.",
        "zh": "城市气象与物联网监测平台需要将海量传感器告警松耦合推送给移动端订阅者，在流量过大时降低传感器采样频率，并在次要分析模块故障时保底维持核心灾害预警能力。",
        "aspects": [
            {"name": "pubsub_decoupling", "slides": [("chapter-7", 45, 2), ("chapter-7", 49, 2), ("chapter-7", 51, 2), ("chapter-13", 21, 1)]},
            {"name": "sampling_demand_control", "slides": [("chapter-8", 21, 2), ("chapter-8", 22, 2)]},
            {"name": "degradation", "slides": [("chapter-5", 31, 2), ("chapter-5", 32, 1)]},
        ],
    },
    {
        "concept": "sc07_multitenant_cloud",
        "en": "A multi-tenant cloud platform must strongly isolate untrusted tenant workloads so one crash cannot compromise neighbors, automatically scale stateless service replicas behind a load balancer, and mitigate long-tail response latency in the cloud.",
        "zh": "多租户云计算托管平台需要强隔离不同租户的运行环境以防止单个故障波及他人，在负载均衡器后对无状态服务实例进行自动弹性伸缩，并应对云环境中的长尾延迟问题。",
        "aspects": [
            {"name": "vm_container_isolation", "slides": [(VIRT, 14, 2), (VIRT, 19, 2), (VIRT, 20, 2), (VIRT, 23, 1)]},
            {"name": "loadbalance_autoscale", "slides": [(VIRT, 50, 2), (VIRT, 56, 2), (VIRT, 60, 2), (VIRT, 62, 1)]},
            {"name": "tail_latency", "slides": [(VIRT, 48, 2), (VIRT, 49, 2), (VIRT, 45, 1)]},
        ],
    },
    {
        "concept": "sc08_log_analytics_pipeline",
        "en": "A clickstream analytics system needs to pass continuous event streams through independent reusable transformation stages and also run massively parallel batch aggregations over petabytes of logs on commodity clusters while moving computation close to data.",
        "zh": "海量日志分析系统一方面需要让流式数据依次经过多个独立可复用的转换处理阶段，另一方面要在廉价机器集群上通过计算向数据靠拢的方式并行统计PB级日志。",
        "aspects": [
            {"name": "pipe_and_filter", "slides": [("chapter-13", 36, 2), ("chapter-13", 37, 2), ("chapter-13", 38, 1)]},
            {"name": "mapreduce_gfs", "slides": [("chapter-13", 54, 2), ("chapter-13", 55, 2), ("chapter-13", 69, 2), ("chapter-13", 70, 1)]},
        ],
    },
    {
        "concept": "sc09_flight_control",
        "en": "Safety-critical avionics control software must compare redundant sensor computation channels to mask a faulty channel, switch over with near-zero downtime via hot standby nodes, and guarantee every periodic control loop finishes before its hard deadline.",
        "zh": "航空飞控等高安全关键软件需要通过多通道冗余结果比对屏蔽故障计算单元，利用热备份实现近乎零中断的故障切换，并严格限制周期性控制任务的执行时间以满足截止期。",
        "aspects": [
            {"name": "voting_tmr", "slides": [("chapter-5", 22, 2), ("chapter-5", 23, 2), ("chapter-5", 20, 1)]},
            {"name": "active_redundancy", "slides": [("chapter-5", 24, 2), ("chapter-14", 10, 1)]},
            {"name": "bound_execution_periodic", "slides": [("chapter-8", 24, 2), ("chapter-8", 50, 2), ("chapter-8", 42, 1)]},
        ],
    },
    {
        "concept": "sc10_legacy_monolith",
        "en": "An enterprise is refactoring a tangled monolith where any change ripples everywhere: they want to split oversized modules into cohesive unidirectional layers with restricted dependencies and insert a runtime intermediary between distributed clients and backend servers.",
        "zh": "企业正在重构一个牵一发动全身的遗留单体系统，希望拆分臃肿模块、建立单向依赖的分层结构以降低耦合，并在分布式客户端和后端服务之间引入运行时中介转发请求。",
        "aspects": [
            {"name": "cohesion_layered", "slides": [("chapter-7", 27, 2), ("chapter-7", 32, 2), ("chapter-13", 8, 2), ("chapter-13", 9, 2), ("chapter-13", 11, 1)]},
            {"name": "broker_intermediary", "slides": [("chapter-13", 15, 2), ("chapter-13", 17, 2), ("chapter-13", 18, 2), ("chapter-7", 31, 1)]},
        ],
    },
    {
        "concept": "sc11_desktop_video_editor",
        "en": "A desktop video editing tool frequently redesigns its user interface without touching rendering algorithms, and users expect to cancel long video exports midway, pause and resume encoding, or restore previous project states after mistakes.",
        "zh": "一款桌面视频剪辑软件需要频繁调整界面展示而不影响底层渲染逻辑，同时要求支持用户中途取消耗时导出、暂停并恢复编码任务，以及误操作后撤销恢复到先前状态。",
        "aspects": [
            {"name": "mvc_pattern", "slides": [("chapter-13", 31, 2), ("chapter-13", 32, 2), ("chapter-13", 35, 1)]},
            {"name": "usability_tactics", "slides": [("chapter-11", 11, 2), ("chapter-11", 12, 2), ("chapter-11", 13, 2)]},
        ],
    },
    {
        "concept": "sc12_financial_trading",
        "en": "A distributed trading engine must minimize execution overhead and resource contention for microsecond latency, detect denial-of-service floods and revoke compromised accounts immediately, and prevent race conditions when concurrent nodes update the same account balance.",
        "zh": "分布式高频金融交易引擎需要降低中间开销和资源争用阻塞以获得极低延迟，能识别拒绝服务攻击并立即吊销异常账号权限，同时防止多节点并发修改同一账户余额引发竞态冲突。",
        "aspects": [
            {"name": "latency_overhead_contention", "slides": [("chapter-8", 15, 2), ("chapter-8", 25, 2), ("chapter-8", 27, 2), ("chapter-8", 29, 1)]},
            {"name": "dos_revoke_security", "slides": [("chapter-9", 17, 2), ("chapter-9", 18, 2), ("chapter-9", 19, 2), ("chapter-9", 35, 2)]},
            {"name": "distributed_coordination", "slides": [(VIRT, 58, 2), (VIRT, 59, 2), ("chapter-5", 36, 1)]},
        ],
    },
    {
        "concept": "sc13_resilience_testing",
        "en": "A microservices team wants to reproduce rare production bugs safely inside an isolated environment by capturing and replaying execution states, and also actively inject random instance terminations and network latency to validate fault tolerance.",
        "zh": "微服务团队希望在隔离沙箱中通过录制和回放状态来复现偶发线上缺陷，并且借鉴混沌工程主动向生产或准生产环境注入实例故障和网络延迟，以验证系统容错韧性。",
        "aspects": [
            {"name": "record_sandbox_testability", "slides": [("chapter-10", 16, 2), ("chapter-10", 17, 2), ("chapter-10", 14, 1), ("chapter-10", 18, 1)]},
            {"name": "chaos_engineering", "slides": [("chapter-10", 25, 2), ("chapter-10", 26, 2), ("chapter-10", 27, 2)]},
        ],
    },
    {
        "concept": "sc14_banking_arch_review",
        "en": "Before committing millions to a new core banking platform, stakeholders want a facilitated workshop to brainstorm and prioritize concrete quality attribute scenarios, followed by an independent architecture evaluation to surface risks, sensitivity points, and tradeoffs.",
        "zh": "在投入重金开发新一代银行核心系统之前，干系人希望先组织研讨会头脑风暴并排序具体的质量属性场景，随后邀请外部专家开展系统化的架构评估以识别风险、敏感点和权衡点。",
        "aspects": [
            {"name": "qaw_requirements", "slides": [("chapter-16", 9, 2), ("chapter-16", 15, 2), ("chapter-16", 17, 2), ("chapter-16", 25, 1)]},
            {"name": "atam_evaluation", "slides": [("chapter-21", 8, 2), ("chapter-21", 13, 2), ("chapter-21", 21, 2), ("chapter-21", 22, 2)]},
        ],
    },
    {
        "concept": "sc15_agile_conferencing",
        "en": "An agile team building a real-time web conferencing product must avoid heavyweight bureaucracy by using risk-driven documentation and experimental spikes, while still building analytic queuing and availability models to verify low-latency and hot-standby targets.",
        "zh": "敏捷团队正在研发实时网络视频会议产品，既要坚持最小必要文档和架构探索实验以保持敏捷，又需要在上线前通过排队论和可用性解析模型量化验证低延迟和主备可靠性指标。",
        "aspects": [
            {"name": "agile_architecture", "slides": [("chapter-15", 11, 2), ("chapter-15", 12, 2), ("chapter-15", 18, 2), ("chapter-15", 21, 2)]},
            {"name": "analytic_modeling", "slides": [("chapter-14", 3, 2), ("chapter-14", 4, 2), ("chapter-14", 6, 2), ("chapter-14", 9, 2), ("chapter-14", 10, 1)]},
        ],
    },
    {
        "concept": "sc16_greenfield_ecommerce",
        "en": "Architects starting a brand-new e-commerce site need to capture architecturally significant requirements and rank them by business impact and technical difficulty in a utility tree, then iteratively decompose elements using generate-and-test design steps.",
        "zh": "架构师从零开始设计全新电商网站，需要先识别架构关键需求并按业务重要性和技术难度构建效用树排序，再通过迭代分解和生成测试循环逐步完成属性驱动的架构设计。",
        "aspects": [
            {"name": "asr_utility_tree", "slides": [("chapter-16", 2, 2), ("chapter-16", 24, 2), ("chapter-16", 25, 2), ("chapter-16", 27, 1)]},
            {"name": "add_design", "slides": [("chapter-17", 7, 2), ("chapter-17", 13, 2), ("chapter-17", 39, 2), ("chapter-17", 48, 1), ("chapter-17", 49, 1)]},
        ],
    },
    {
        "concept": "sc17_logistics_soa",
        "en": "A global logistics group must coordinate multi-step shipping workflows across legacy SOAP and modern REST partner services via an enterprise service bus, while deferring routing rules and endpoint bindings until runtime configuration.",
        "zh": "大型物流集团需要通过服务编排和企业服务总线整合遗留SOAP与现代REST合作伙伴接口以完成跨系统协同，并要求将路由规则和接口绑定延迟到部署或运行时动态配置。",
        "aspects": [
            {"name": "soa_orchestration", "slides": [("chapter-6", 9, 2), ("chapter-6", 40, 2), ("chapter-13", 42, 2), ("chapter-13", 44, 2), ("chapter-13", 45, 1)]},
            {"name": "defer_binding", "slides": [("chapter-7", 41, 2), ("chapter-7", 42, 2), ("chapter-4", 24, 1)]},
        ],
    },
    {
        "concept": "sc18_mobile_edge_app",
        "en": "A mobile cloud navigation app running on battery-powered devices must conserve energy and survive sudden power loss cleanly, while caching hot map data and offloading tasks between nearby edge cloudlets and remote cloud servers to minimize latency.",
        "zh": "运行在电池供电终端上的移动云导航应用需要监控和节约能耗并容忍突发断电重启，同时结合数据缓存以及边缘云与远端云之间的负载均衡任务调度来降低访问延迟。",
        "aspects": [
            {"name": "mobile_energy_power", "slides": [(VIRT, 66, 2), (VIRT, 68, 2), (VIRT, 69, 2)]},
            {"name": "caching_cloudlet_offload", "slides": [("chapter-8", 32, 2), (VIRT, 103, 2), (VIRT, 104, 2), (VIRT, 109, 1)]},
        ],
    },
    {
        "concept": "sc19_course_registration",
        "en": "A university course registration system separates web presentation, business logic, and database across physical tiers using MVC, and must remain responsive and available during semester enrollment peaks via caching and warm standby servers.",
        "zh": "高校选课系统采用多层部署与MVC结构分离界面、业务逻辑和数据库，同时需要在每学期选课高峰期通过数据缓存、副本并发和温备冗余保持系统高可用与快速响应。",
        "aspects": [
            {"name": "multitier_mvc", "slides": [("chapter-13", 31, 2), ("chapter-13", 32, 2), ("chapter-13", 73, 2), ("chapter-13", 74, 2), ("chapter-13", 92, 2)]},
            {"name": "caching_redundancy", "slides": [("chapter-8", 32, 2), ("chapter-8", 30, 1), ("chapter-5", 25, 2), ("chapter-5", 24, 1)]},
        ],
    },
    {
        "concept": "sc20_telemetry_sdk",
        "en": "An engineering team wants to prevent code-architecture drift by embedding architectural rules in reusable frameworks and code templates, while eliminating cyclic dependencies and non-determinism so automated unit and integration tests run reliably.",
        "zh": "基础架构团队希望借助框架和代码模板将架构设计固化到实现中避免代码与架构脱节，同时消除模块循环依赖和并发不确定性，使自动化单元测试与集成测试稳定可靠。",
        "aspects": [
            {"name": "impl_templates_frameworks", "slides": [("chapter-19", 2, 2), ("chapter-19", 4, 2), ("chapter-19", 5, 2), ("chapter-19", 8, 1), ("chapter-19", 9, 1)]},
            {"name": "limit_complexity_testability", "slides": [("chapter-10", 20, 2), ("chapter-10", 21, 2), ("chapter-19", 7, 1)]},
        ],
    },
    {
        "concept": "sc21_public_api_gateway",
        "en": "A public-facing API gateway must inspect incoming traffic signatures for intrusion attempts, minimize exposed access points and enforce role permissions, and throttle excessive request rates so abusive clients cannot starve normal traffic.",
        "zh": "面向公网的API网关需要比对流量特征以检测入侵攻击、缩减暴露攻击面并执行权限访问控制，同时对过高频率的请求进行限流与优先级管控，避免恶意流量耗尽资源。",
        "aspects": [
            {"name": "intrusion_exposure_auth", "slides": [("chapter-9", 16, 2), ("chapter-9", 30, 2), ("chapter-9", 31, 2), ("chapter-9", 29, 1)]},
            {"name": "limit_event_rate_priority", "slides": [("chapter-8", 22, 2), ("chapter-8", 23, 2), ("chapter-8", 33, 1)]},
        ],
    },
    {
        "concept": "sc22_cloud_failover_health",
        "en": "In a multi-instance cloud service where responses bypass the load balancer directly back to clients, the platform needs active health checks to spot dead nodes, stateless instance design for instant replacement, and dynamic reconfiguration after node failures.",
        "zh": "在响应路径绕过负载均衡器的多实例云服务中，平台需要引入主动健康检查机制及时发现失效实例，通过无状态服务设计让新实例无缝接管请求，并在节点故障后动态重新分配职责。",
        "aspects": [
            {"name": "lb_health_check", "slides": [(VIRT, 52, 2), (VIRT, 53, 2), ("chapter-5", 16, 1), ("chapter-5", 17, 1)]},
            {"name": "stateless_reconfiguration", "slides": [(VIRT, 55, 2), (VIRT, 56, 2), ("chapter-5", 32, 2), ("chapter-5", 25, 1)]},
        ],
    },
    {
        "concept": "sc23_shared_data_portal",
        "en": "Multiple independent enterprise analytics modules need to read and update a persistent central repository without talking directly to each other, while maintaining multiple computation replicas and memory caches to avoid database contention bottlenecks.",
        "zh": "多个企业分析模块需要围绕统一持久化数据仓库共享和读写数据而不直接通信，同时通过部署多个计算副本和内存数据缓存来缓解共享资源争用造成的阻塞瓶颈。",
        "aspects": [
            {"name": "shared_data_pattern", "slides": [("chapter-13", 49, 2), ("chapter-13", 50, 2), ("chapter-13", 52, 2), ("chapter-1", 70, 1), ("chapter-1", 71, 1)]},
            {"name": "replicas_caching_contention", "slides": [("chapter-8", 30, 2), ("chapter-8", 32, 2), ("chapter-8", 15, 1)]},
        ],
    },
    {
        "concept": "sc24_autonomous_sensor",
        "en": "An autonomous vehicle control unit translates raw sensor signals through a layered sensor stack under strict periodic timing bounds, and must proactively take degrading hardware components offline or ignore corrupted sensor streams before a system crash.",
        "zh": "自动驾驶控制单元需要通过传感器软件栈解析原始环境数据并保证周期性实时任务的执行上限，同时借助预测模型在部件彻底失效前主动下线维护或忽略异常传感器的错误消息。",
        "aspects": [
            {"name": "sensor_stack_realtime", "slides": [(VIRT, 75, 2), (VIRT, 76, 2), ("chapter-8", 24, 2), ("chapter-8", 50, 1)]},
            {"name": "prevent_faults_ignore", "slides": [("chapter-5", 30, 2), ("chapter-5", 33, 2), ("chapter-5", 34, 2), ("chapter-5", 20, 1)]},
        ],
    },
    {
        "concept": "sc25_serverless_event_mesh",
        "en": "A cloud-native backend packages lightweight microservices into containers for fast cold starts and on-demand serverless FaaS execution, and connects services asynchronously using topic-based and content-based event filtering middleware.",
        "zh": "云原生后端采用轻量级容器打包微服务以实现秒级冷启动与按请求动态分配的无服务器FaaS执行，并通过支持主题过滤和内容过滤的异步事件中间件连接各服务。",
        "aspects": [
            {"name": "containers_serverless", "slides": [(VIRT, 18, 2), (VIRT, 19, 2), (VIRT, 26, 2), (VIRT, 27, 2)]},
            {"name": "pubsub_event_filtering", "slides": [("chapter-7", 55, 2), ("chapter-7", 56, 2), ("chapter-7", 58, 2), ("chapter-7", 45, 1), ("chapter-13", 21, 1)]},
        ],
    },
]
