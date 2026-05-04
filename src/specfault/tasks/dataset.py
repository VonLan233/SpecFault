"""Task definitions and dataset loader."""

from __future__ import annotations

from specfault.models import Task


TASKS: list[Task] = [
    Task(
        id="req_001",
        name="User Authentication",
        category="software_req",
        input_text="""The system must require users to authenticate before accessing sensitive data.
Authentication must use JWT tokens with a maximum expiration time of 24 hours.
Passwords must be hashed using bcrypt with a minimum cost factor of 12.
Failed login attempts must be limited to 5 per hour per IP address.
The system must support two-factor authentication via TOTP.""",
        expected_output={
            "requirements": [
                {"id": "REQ-001", "type": "functional", "category": "security", "priority": "critical"},
                {"id": "REQ-002", "type": "non_functional", "category": "security", "priority": "critical"},
                {"id": "REQ-003", "type": "non_functional", "category": "security", "priority": "high"},
                {"id": "REQ-004", "type": "non_functional", "category": "security", "priority": "high"},
                {"id": "REQ-005", "type": "functional", "category": "security", "priority": "medium"},
            ]
        },
    ),
    Task(
        id="req_002",
        name="Data Export Feature",
        category="software_req",
        input_text="""Users must be able to export their data in CSV or JSON format.
The export must complete within 30 seconds for datasets up to 10,000 rows.
Large datasets must be processed asynchronously with email notification.
Exported files must be encrypted with AES-256 before download.
The system must retain export logs for audit purposes for 90 days.""",
        expected_output={"requirements": [{"id": "REQ-006"}, {"id": "REQ-007"}, {"id": "REQ-008"}, {"id": "REQ-009"}, {"id": "REQ-010"}]},
    ),
    Task(
        id="req_003",
        name="API Rate Limiting",
        category="software_req",
        input_text="""The API must enforce rate limiting to prevent abuse.
Authenticated users are limited to 1000 requests per hour.
Anonymous users are limited to 100 requests per hour.
When the limit is exceeded, the API must return HTTP 429 with Retry-After header.
Rate limit counters must be stored in Redis with a TTL of 1 hour.""",
        expected_output={"requirements": [{"id": "REQ-011"}, {"id": "REQ-012"}, {"id": "REQ-013"}, {"id": "REQ-014"}, {"id": "REQ-015"}]},
    ),
    Task(
        id="req_004",
        name="Malaysian SSM Registration",
        category="compliance",
        input_text="""A foreign company wishing to register a subsidiary in Malaysia must:
Submit Form 13A for name availability search to SSM.
Appoint at least one director who is ordinarily resident in Malaysia.
Maintain a registered office in Malaysia with a local address.
File annual returns within 30 days of the anniversary of incorporation.
The company secretary must be a member of MAICSA or LSAM.""",
        expected_output={"requirements": [{"id": "COM-001"}, {"id": "COM-002"}, {"id": "COM-003"}, {"id": "COM-004"}, {"id": "COM-005"}]},
    ),
    Task(
        id="req_005",
        name="Payment Processing",
        category="software_req",
        input_text="""The system must integrate with Stripe for credit card processing.
All card data must be handled according to PCI DSS Level 1 standards.
Payments must support 3D Secure authentication for transactions over $100.
Failed payments must be retried up to 3 times with exponential backoff.
Refund requests must be processed within 5 business days.""",
        expected_output={"requirements": [{"id": "REQ-016"}, {"id": "REQ-017"}, {"id": "REQ-018"}, {"id": "REQ-019"}, {"id": "REQ-020"}]},
    ),
    Task(
        id="req_006",
        name="LHDN Tax Filing",
        category="compliance",
        input_text="""Companies must file annual tax returns with LHDN by 30 June each year.
Estimated tax payments must be made in 12 monthly instalments via CP204.
Companies with paid-up capital exceeding RM 2.5 million are subject to a 24% corporate tax rate.
All tax filings must be submitted through the e-Filing system.
Late submissions incur a penalty of 10% of the tax payable.""",
        expected_output={"requirements": [{"id": "COM-006"}, {"id": "COM-007"}, {"id": "COM-008"}, {"id": "COM-009"}, {"id": "COM-010"}]},
    ),
    Task(
        id="req_007",
        name="File Upload System",
        category="software_req",
        input_text="""Users must be able to upload files up to 100MB in size.
Supported formats are PDF, DOCX, PNG, and JPG.
Uploaded files must be scanned for malware before storage.
Files must be stored in S3 with server-side encryption enabled.
The system must generate thumbnail previews for image files.""",
        expected_output={"requirements": [{"id": "REQ-021"}, {"id": "REQ-022"}, {"id": "REQ-023"}, {"id": "REQ-024"}, {"id": "REQ-025"}]},
    ),
    Task(
        id="req_008",
        name="Notification Service",
        category="software_req",
        input_text="""The system must send email notifications for critical events.
Notifications must be delivered within 60 seconds of the triggering event.
Email templates must support i18n for English, Chinese, and Malay.
Failed notifications must be queued for retry with a maximum of 5 attempts.
Users must be able to opt out of non-critical notifications.""",
        expected_output={"requirements": [{"id": "REQ-026"}, {"id": "REQ-027"}, {"id": "REQ-028"}, {"id": "REQ-029"}, {"id": "REQ-030"}]},
    ),
    Task(
        id="req_009",
        name="MIDA Investment Incentive",
        category="compliance",
        input_text="""Companies applying for Pioneer Status must:
Be engaged in promoted activities listed in the Promotion of Investments Act 1986.
Achieve at least 30% Malaysian equity ownership for manufacturing projects.
Incur capital expenditure of at least RM 500,000.
Submit application via MIDA online portal with a detailed business plan.
Pioneer Status provides a tax exemption of 70% or 100% for 5-10 years.""",
        expected_output={"requirements": [{"id": "COM-011"}, {"id": "COM-012"}, {"id": "COM-013"}, {"id": "COM-014"}, {"id": "COM-015"}]},
    ),
    Task(
        id="req_010",
        name="Search Functionality",
        category="software_req",
        input_text="""The system must provide full-text search across all documents.
Search results must be ranked by relevance using TF-IDF scoring.
Results must be returned within 2 seconds for queries under 100 characters.
The system must support boolean operators (AND, OR, NOT) in search queries.
Search logs must be anonymized before storage.""",
        expected_output={"requirements": [{"id": "REQ-031"}, {"id": "REQ-032"}, {"id": "REQ-033"}, {"id": "REQ-034"}, {"id": "REQ-035"}]},
    ),
    Task(
        id="req_011",
        name="Caching Strategy",
        category="software_req",
        input_text="""The system must implement a multi-layer caching strategy.
Frequently accessed data must be cached in Redis with a TTL of 5 minutes.
Static assets must be cached at the CDN level for 24 hours.
Cache invalidation must propagate within 10 seconds across all nodes.
The system must support cache warming during deployment.""",
        expected_output={"requirements": [{"id": "REQ-036"}, {"id": "REQ-037"}, {"id": "REQ-038"}, {"id": "REQ-039"}, {"id": "REQ-040"}]},
    ),
    Task(
        id="req_012",
        name="Audit Logging",
        category="software_req",
        input_text="""All user actions modifying data must be logged for audit purposes.
Audit logs must include timestamp, user ID, action type, and before/after state.
Logs must be immutable and stored in a separate database from application data.
Audit records must be retained for 7 years per regulatory requirements.
Administrators must be able to generate audit reports filtered by date range and user.""",
        expected_output={"requirements": [{"id": "REQ-041"}, {"id": "REQ-042"}, {"id": "REQ-043"}, {"id": "REQ-044"}, {"id": "REQ-045"}]},
    ),
    Task(
        id="req_013",
        name="Data Retention Policy",
        category="compliance",
        input_text="""Personal data must be retained only as long as necessary for the specified purpose.
Inactive user accounts must be anonymized after 2 years of inactivity.
Users have the right to request deletion of their personal data within 30 days.
Data retention schedules must be documented and reviewed annually.
Backup data must be encrypted and deleted according to the retention schedule.""",
        expected_output={"requirements": [{"id": "COM-016"}, {"id": "COM-017"}, {"id": "COM-018"}, {"id": "COM-019"}, {"id": "COM-020"}]},
    ),
    Task(
        id="req_014",
        name="Mobile Responsive Design",
        category="software_req",
        input_text="""The web application must be fully responsive on mobile devices.
All core functionality must work on screens as small as 320px width.
Touch targets must be at least 44x44 pixels.
The application must pass Google Lighthouse mobile usability audit with score >= 90.
Images must be served in WebP format with JPEG fallback for older browsers.""",
        expected_output={"requirements": [{"id": "REQ-046"}, {"id": "REQ-047"}, {"id": "REQ-048"}, {"id": "REQ-049"}, {"id": "REQ-050"}]},
    ),
    Task(
        id="req_015",
        name="GDPR Compliance",
        category="compliance",
        input_text="""The system must obtain explicit consent before collecting personal data.
Users must be able to access, rectify, and erase their personal data.
Data breaches must be reported to supervisory authorities within 72 hours.
Privacy impact assessments must be conducted for high-risk processing.
Data processing agreements must be in place with all third-party processors.""",
        expected_output={"requirements": [{"id": "COM-021"}, {"id": "COM-022"}, {"id": "COM-023"}, {"id": "COM-024"}, {"id": "COM-025"}]},
    ),
    Task(
        id="req_016",
        name="Database Migration",
        category="software_req",
        input_text="""Database schema changes must be applied through versioned migration scripts.
Migrations must be reversible and tested in a staging environment before production.
Zero-downtime deployments must use blue-green database migration strategies.
Rollback procedures must be documented and tested quarterly.
Migration logs must record execution time and any errors encountered.""",
        expected_output={"requirements": [{"id": "REQ-051"}, {"id": "REQ-052"}, {"id": "REQ-053"}, {"id": "REQ-054"}, {"id": "REQ-055"}]},
    ),
    Task(
        id="req_017",
        name="Accessibility Standards",
        category="software_req",
        input_text="""The application must comply with WCAG 2.1 Level AA standards.
All images must have descriptive alt text.
Keyboard navigation must be fully supported for all interactive elements.
Color contrast ratios must meet minimum 4.5:1 for normal text.
Screen reader compatibility must be tested with NVDA and VoiceOver.""",
        expected_output={"requirements": [{"id": "REQ-056"}, {"id": "REQ-057"}, {"id": "REQ-058"}, {"id": "REQ-059"}, {"id": "REQ-060"}]},
    ),
    Task(
        id="req_018",
        name="Malaysian Employment Act",
        category="compliance",
        input_text="""Employees working more than 8 hours per day must receive overtime pay.
Annual leave entitlement must be minimum 14 days for employees with 1-2 years of service.
Maternity leave must be minimum 98 consecutive days.
Termination without cause requires minimum 30 days notice or payment in lieu.
Employers must contribute to EPF and SOCSO for all eligible employees.""",
        expected_output={"requirements": [{"id": "COM-026"}, {"id": "COM-027"}, {"id": "COM-028"}, {"id": "COM-029"}, {"id": "COM-030"}]},
    ),
    Task(
        id="req_019",
        name="CI/CD Pipeline",
        category="software_req",
        input_text="""All code changes must pass automated tests before merging to main branch.
Code coverage must be maintained at minimum 80%.
Security scanning must be performed on all dependencies.
Deployments to production must require manual approval from a senior engineer.
Rollback to previous version must complete within 5 minutes.""",
        expected_output={"requirements": [{"id": "REQ-061"}, {"id": "REQ-062"}, {"id": "REQ-063"}, {"id": "REQ-064"}, {"id": "REQ-065"}]},
    ),
    Task(
        id="req_020",
        name="Disaster Recovery",
        category="software_req",
        input_text="""Critical systems must have a Recovery Time Objective (RTO) of 4 hours.
Recovery Point Objective (RPO) must not exceed 1 hour of data loss.
Backups must be tested for restorability monthly.
A secondary datacenter must be available for failover.
Disaster recovery plans must be updated and drilled annually.""",
        expected_output={"requirements": [{"id": "REQ-066"}, {"id": "REQ-067"}, {"id": "REQ-068"}, {"id": "REQ-069"}, {"id": "REQ-070"}]},
    ),
    Task(
        id="req_021",
        name="API Versioning",
        category="software_req",
        input_text="""API changes must follow semantic versioning principles.
Breaking changes require a new major version and 6-month deprecation period.
API versions must be specified in the URL path (/v1/, /v2/).\nVersion sunset dates must be communicated 12 months in advance.
Documentation must be maintained for all active API versions.""",
        expected_output={"requirements": [{"id": "REQ-071"}, {"id": "REQ-072"}, {"id": "REQ-073"}, {"id": "REQ-074"}, {"id": "REQ-075"}]},
    ),
    Task(
        id="req_022",
        name="Personal Data Protection Act (PDPA)",
        category="compliance",
        input_text="""Data users must register with the Personal Data Protection Commissioner.
Data subjects must be informed of the purpose for data collection.
Transfer of personal data outside Malaysia requires consent or adequacy determination.
Data users must appoint a data protection officer if processing is extensive.
Complaints must be investigated and resolved within 21 days.""",
        expected_output={"requirements": [{"id": "COM-031"}, {"id": "COM-032"}, {"id": "COM-033"}, {"id": "COM-034"}, {"id": "COM-035"}]},
    ),
    Task(
        id="req_023",
        name="Performance Monitoring",
        category="software_req",
        input_text="""Application performance must be monitored using APM tools.
Page load time must not exceed 3 seconds for 95th percentile of users.
Error rates must be kept below 0.1% of all requests.
Database query performance must be monitored and slow queries logged.
Alert thresholds must be configured for CPU, memory, and disk usage.""",
        expected_output={"requirements": [{"id": "REQ-076"}, {"id": "REQ-077"}, {"id": "REQ-078"}, {"id": "REQ-079"}, {"id": "REQ-080"}]},
    ),
    Task(
        id="req_024",
        name="Multi-Factor Authentication",
        category="software_req",
        input_text="""Administrators must be required to use multi-factor authentication.
MFA methods must include TOTP and hardware security keys.
Backup codes must be provided during MFA setup.
MFA enforcement must be configurable per user role.
Failed MFA attempts must lock the account for 30 minutes after 3 failures.""",
        expected_output={"requirements": [{"id": "REQ-081"}, {"id": "REQ-082"}, {"id": "REQ-083"}, {"id": "REQ-084"}, {"id": "REQ-085"}]},
    ),
    Task(
        id="req_025",
        name="Environmental Regulations",
        category="compliance",
        input_text="""Manufacturing facilities must obtain Department of Environment approval.
Effluent discharge must meet standards specified in the Environmental Quality Act 1974.
Hazardous waste must be handled by licensed contractors only.
Environmental impact assessments must be conducted for new projects.
Annual environmental audits must be submitted to DOE.""",
        expected_output={"requirements": [{"id": "COM-036"}, {"id": "COM-037"}, {"id": "COM-038"}, {"id": "COM-039"}, {"id": "COM-040"}]},
    ),
    Task(
        id="req_026",
        name="Session Management",
        category="software_req",
        input_text="""User sessions must expire after 30 minutes of inactivity.
Concurrent sessions per user must be limited to 3.
Session tokens must be rotated after password changes.
Sessions must be invalidated on logout from all devices.
Session metadata must include IP address and user agent for security monitoring.""",
        expected_output={"requirements": [{"id": "REQ-086"}, {"id": "REQ-087"}, {"id": "REQ-088"}, {"id": "REQ-089"}, {"id": "REQ-090"}]},
    ),
    Task(
        id="req_027",
        name="Data Encryption",
        category="software_req",
        input_text="""All data at rest must be encrypted using AES-256.
Data in transit must use TLS 1.3 or higher.
Encryption keys must be managed through a Hardware Security Module (HSM).
Key rotation must occur automatically every 90 days.
Encrypted data must be decryptable only by authorized services.""",
        expected_output={"requirements": [{"id": "REQ-091"}, {"id": "REQ-092"}, {"id": "REQ-093"}, {"id": "REQ-094"}, {"id": "REQ-095"}]},
    ),
    Task(
        id="req_028",
        name="Intellectual Property Protection",
        category="compliance",
        input_text="""Employees must assign all inventions created during employment to the company.
Confidential information must be protected under signed non-disclosure agreements.
Trademark registrations must be maintained and renewed before expiration.
Copyright notices must be included on all proprietary software and documentation.
IP infringement claims must be reported to legal counsel within 48 hours.""",
        expected_output={"requirements": [{"id": "COM-041"}, {"id": "COM-042"}, {"id": "COM-043"}, {"id": "COM-044"}, {"id": "COM-045"}]},
    ),
    Task(
        id="req_029",
        name="Load Balancing",
        category="software_req",
        input_text="""Traffic must be distributed across multiple application servers.
Health checks must be performed every 10 seconds on all backend instances.
Failed instances must be automatically removed from the pool within 30 seconds.
Sticky sessions must be supported for stateful applications.
Load balancer logs must record request distribution and backend response times.""",
        expected_output={"requirements": [{"id": "REQ-096"}, {"id": "REQ-097"}, {"id": "REQ-098"}, {"id": "REQ-099"}, {"id": "REQ-100"}]},
    ),
    Task(
        id="req_030",
        name="Anti-Money Laundering (AML)",
        category="compliance",
        input_text="""Financial institutions must conduct customer due diligence before onboarding.
Suspicious transactions must be reported to Bank Negara Malaysia within 24 hours.
Transaction monitoring systems must screen against sanctions lists daily.
Records of all CDD measures must be retained for 6 years after account closure.
AML compliance officers must be appointed at senior management level.""",
        expected_output={"requirements": [{"id": "COM-046"}, {"id": "COM-047"}, {"id": "COM-048"}, {"id": "COM-049"}, {"id": "COM-050"}]},
    ),
]


def load_task(task_id: str) -> Task:
    """Load a task by ID."""
    for task in TASKS:
        if task.id == task_id:
            return task
    raise ValueError(f"Task {task_id} not found")


def load_all_tasks() -> list[Task]:
    """Load all tasks."""
    return TASKS.copy()
