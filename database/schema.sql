-- 用户表
CREATE TABLE IF NOT EXISTS user (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    age INTEGER,
    register_time DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- 用户画像
CREATE TABLE IF NOT EXISTS user_profile (
    user_id INTEGER PRIMARY KEY,
    cognitive_level INTEGER,
    math_level INTEGER,
    attention_span INTEGER,
    FOREIGN KEY(user_id) REFERENCES user(user_id)
);

-- 学习会话
CREATE TABLE IF NOT EXISTS learning_session (
    session_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    start_time DATETIME,
    end_time DATETIME,
    duration INTEGER,
    FOREIGN KEY(user_id) REFERENCES user(user_id)
);

-- 学习行为
CREATE TABLE IF NOT EXISTS learning_action (
    action_id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id INTEGER,
    user_id INTEGER,
    knowledge_id TEXT,
    action_type TEXT,
    is_completed INTEGER,
    score REAL,
    time_spent INTEGER,
    action_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(session_id) REFERENCES learning_session(session_id),
    FOREIGN KEY(user_id) REFERENCES user(user_id)
);

-- 知识点进度
CREATE TABLE IF NOT EXISTS knowledge_progress (
    user_id INTEGER,
    knowledge_id TEXT,
    learn_count INTEGER DEFAULT 0,
    correct_rate REAL DEFAULT 0,
    last_learn_time DATETIME,
    mastery_level REAL DEFAULT 0,
    PRIMARY KEY (user_id, knowledge_id),
    FOREIGN KEY(user_id) REFERENCES user(user_id)
);

-- 掌握度快照
CREATE TABLE IF NOT EXISTS knowledge_mastery (
    user_id INTEGER,
    knowledge_id TEXT,
    mastery_level REAL,             -- 0.0 ~ 1.0
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, knowledge_id),
    FOREIGN KEY(user_id) REFERENCES user(user_id)
);
--SQLite = 记录“这个孩子目前掌握到什么程度”
--Neo4j = 决定“接下来学什么”

-- 兴趣模型
CREATE TABLE IF NOT EXISTS interest_profile (
    user_id INTEGER,
    knowledge_category TEXT,
    interest_score REAL,
    update_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, knowledge_category),
    FOREIGN KEY(user_id) REFERENCES user(user_id)
);

-- 学习记录
CREATE TABLE IF NOT EXISTS learning_record (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    knowledge_id TEXT NOT NULL,
    action_type TEXT,              -- 学习 / 练习 / 测试
    score REAL,                     -- 得分或正确率
    duration INTEGER,               -- 学习时长（秒）
    is_correct INTEGER,             -- 0 / 1
    record_time DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES user(user_id)
);

--learning_action
--→ 细粒度过程日志（会话内行为）

--learning_record
--→ 抽象后的统一学习事件（算法输入）

--📌 这是合理冗余，属于数据仓库里的 ODS → DWD 关系
--不是设计失误。