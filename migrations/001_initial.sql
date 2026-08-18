CREATE TABLE approved_procedures (id VARCHAR(80) PRIMARY KEY, title VARCHAR(180) NOT NULL, body TEXT NOT NULL, approved_by VARCHAR(180) NOT NULL, status VARCHAR(40) NOT NULL);
CREATE TABLE knowledge_retrieval_events (id VARCHAR(80) PRIMARY KEY, actor VARCHAR(140) NOT NULL, query_text VARCHAR(500) NOT NULL, procedure_id VARCHAR(80) NOT NULL, created_at TIMESTAMP NOT NULL);
CREATE TABLE maintenance_decisions (id VARCHAR(80) PRIMARY KEY, retrieval_event_id VARCHAR(80) NOT NULL, risk_level VARCHAR(20) NOT NULL, recommended_action TEXT NOT NULL, created_at TIMESTAMP NOT NULL);

