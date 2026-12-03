---
tags: [orra-erp, moc, home]
aliases: [Home, MOC, Orra-ERP Map]
---
# Overview

> [!summary] What this vault is
> Orra-ERP wiki that will be one organize knowledge base that developers, AI agents can use to understand the system, its business processes, architecture, permissions, UI/UX refinements and development roadmap

# What Orra-ERP

## Understanding how a construction company actually works

A construction company is not a collection of independent departments that simply create and approve records.

It is an interconnected organization where:
- Management establishes authority and commercial direction.
- Project Managers coordinate the overall projects.
- Architects and Engineers prepare, review and resolve technical matters.
- Consultants provide specialized professional review. 
- Site Personnel execute physical work.
- Human Resources manages the workforce.
- Finance controls financial transactions and expenditures.
- IT maintains the system and its access.
- Administrative personnel maintain company records and organizational operations.


## Interconnected Workflow
![[Pasted image 20261202233739.png]]


## System Interaction Concept

A construction workflow should always answer four questions:
1. What is currently happening?
2. Who is responsible for the next action
3. What information or decision is required?
4. What happens after that actions?

| Record    | Status                      | Ball in Court   | Expected Actions             |
| --------- | --------------------------- | --------------- | ---------------------------- |
| RFA-001   | Awaiting technical response | Consultant      | Provide classification       |
| RFA-014   | For review                  | Architect       | Review submissions           |
| PR-023    | Awaiting for endorsement    | Project Manager | Validate project necessity   |
| PR-023    | For financial approval      | Finance Manager | Review budget availability   |
| Issue-018 | Corrective work             | Site personnel  | Complete correction          |
| Issue-018 | For verification            | Engineer        | Inspect completed correction |
**Recommendation**: 
Make the current responsible person visible on every workflow record
Do not force users to open multiple pages just to discover whose turn it is 

A good record header should show:
![[Pasted image 20261203222510.png]]

# Realistic Role-based Workflows

## Owner
**Primary Responsibility**: 
	Organizational oversight, business decisions and company-level accountability
	The Owner should not be expected to perform routine data entry or supervise every individual task

**Real-world responsibilities**
- Review the company's active construction portfolio.
- Monitor project health and major delays.
- Review financial exposure and significant budget changes.
- Monitor major contractual and operational risks.
- Make decisions requiring owner-level authority.
- Review management reports.
- Ensure the organization is operating within its policies.

**Realistic workflow**
**Owner's management cycle**

1. Open company overview
	See active projects, delayed projects, financial alerts and pending high-level decisions.
2. Investigate exceptions
	Open a project with unusual cost movement, a significant delay or an unresolved issue.
3. Review supporting information
	View the PM's report, approved documents and related financial or technical records.
4. Make an authorized decision
	Approve or reject only matters within the Owner's defined authority.
5. Monitor the result
	See whether the decision has been carried out

### Suggested Interface
![[Pasted image 20261203223711.png]]

**Suggested Screen Arrangement**
- Top: Active projects, delayed projects, high-risk projects.
- Center: Portfolio table with project name, PM, health, lifecycle, completion and last update.
- Right: Decisions awaiting Owner actions.
- Bottom: Recent management reports and significant events.

**Important**: The Owner should see exceptions requiring attention, not hundreds of ordinary task updates.

## Admin
**Primary responsibility**: 
	Company administration, controlled records, and administrative coordination.
	Admin should maintain the organization's operational structure without becoming the default approver of every business transactions.

**Real-world responsibilities**:
- Maintain company-level operational information
- Maintain authorized project administrative records.
- Coordinate administrative documentation
- Monitor required notices, contracts and other records.
- Maintain applicable company directories.
- Assist with organizational compliance
- Handle administrative checkpoints assigned by the approved workflows.

**Realistic Workflow**
1. Receiver an administrative request or notifications
2. Open the relevant employee, project, or document records.
3. Check completeness and validity
4. Identify missing documents or information
5. Request corrections from the responsible department.
6. Record the verified information
7. Close the administrative action
8. Preserve its history

**Example: New project registration**

A PM reports that a project has been awarded.

- Admin receives the project registration request.
    
- Admin checks the client, project identity, and supporting information.
    
- Admin ensures that the applicable NOA and contract records are present.
    
- The PM receives the updated project reference.
    
- The project proceeds through its appropriate operational stages.
    

The PM remains responsible for project execution. Admin maintains the applicable administrative records.

### Suggested Interface
![[Pasted image 20261203224532.png]] 
**Recommended modules:**
- Administrative requests.
- Project records
- Document completeness
- Company directories
- Expiring records
- Recent administrative changes.

## IT Designer
**Primary responsibility:** 
	Application administration, account provisioning, access control, and system reliability

**Real-world responsibilities:**
- Create and manage user accounts.
- Provision access following authorization
- Assign approved roles
- Deactivate accounts during offboarding.
- Troubleshoot application problems.
- Monitor system-level erros
- Maintain configuration and integrations.
- Assist users who cannot access the applications.

**Realistic workflow: Employee account creation**
1. HR creates or confirms the employee record.
2. Authorized request reaches IT.
3. IT verifies the request and the required role
4. IT provisions the account.
5. Employee receives access instructions
6. Employee logs in and verifies access.

### **Suggested interface**

**IT Administration Center**

- User directory.
    
- Pending account requests.
    
- Active and deactivated accounts.
    
- Role assignment.
    
- Authentication and security events.
    
- Application health.
    
- Failed login and access troubleshooting.
    

Never allow an IT interface to bypass backend authorization or automatically elevate its own permissions.

## Project Manager

**Primary Responsibility:**
	Project delivery, coordination, accountability, and communication. 
	The PM is the primary operational coordinator between technical personnel, site execution, administration, Finance, and the client.

**Real-world responsibilities**
- Establish and maintain the project execution plan.
- Coordinate Architects, Engineers, Consultants, and Site Personnel.
- Monitor progress and milestones.
- Review project risks and unresolved issues.
- Coordinate RFIs and RFAs.
- Endorse project-related purchasing requests.
- Coordinate project meetings.
- Maintain project reporting.
- Escalate issues that threaten the schedule, budget, or project objectives.

**Realistic workflow: Project Execution**
1. Review the project
	 Check the project lifecycle, schedule, scope, personnel, and outstanding work.
2. Assign and coordinate work
    Ensure the appropriate Engineer, Architect, Consultant, or site team owns each activity.
3. Monitor daily operations
    Review submitted site reports, issues, progress, and pending correspondence.
4. Resolve coordination problems
    Follow up on overdue responses, missing information, and delayed work.
5. Review project impacts
    Determine whether an issue affects the schedule, cost, quality, or scope.
6. Report project condition
    Communicate project status and required decisions to management.

**Example: A site issue that affects construction**
1. Site Personnel records an issue with a concrete installation.
    
2. Engineer receives the issue and inspects it.
    
3. Engineer determines whether technical clarification is necessary.
    
4. An RFI is created if information from another party is required.
    
5. PM coordinates the submission and monitors the response.
    
6. Architect or Consultant provides clarification as appropriate.
    
7. Engineer determines the corrective requirements.
    
8. PM coordinates the correction with Site Personnel.
    
9. Engineer verifies the result.
    
10. The issue is closed with supporting evidence.


**Suggested interface**
**PM Project Control Center**
![[Pasted image 20261203225759.png]]
**Recommended Layout**
- Project identity and current lifecycle.
    
- Overall project health.
    
- Milestones and schedule.
    
- My pending decisions.
    
- RFIs/RFAs awaiting response.
    
- Active site issues.
    
- Procurement and financial checkpoints.
    
- Recent project activity.
    

A PM should be able to identify the five most urgent matters within a few seconds of opening the project.


## Human Resources

**Primary Responsibility:** Workforce records, employment documentation, attendance administration, and payroll preparation.

**Real-world responsibilities:**
- Maintain employee records.
    
- Maintain employment contracts and related documents.
    
- Record employee onboarding and offboarding.
    
- Monitor attendance.
    
- Review attendance exceptions.
    
- Prepare payroll batches.
    
- Coordinate payroll discrepancies.
    
- Maintain applicable personnel records.

**Realistic workflow:**
1. Employee records attendance
    
    Employee uses the appropriate attendance interface.
    
2. HR reviews exceptions
    
    HR checks missing punches, duplicate records, and out-of-geofence submissions.
    
3. HR verifies records
    
    Corrected or confirmed attendance is included in the applicable cutoff.
    
4. HR prepares payroll
    
    Prepare the payroll batch using the approved company rules.
    
5. Finance reviews payroll
    
    Finance checks the batch and returns discrepancies or approves it.
    
6. HR completes the next authorized checkpoint
    
    Handle corrections and any required post-approval processing


**Example:**
HR should not have to inspect every employee's attendance individually.

Provide:

- Missing attendance.
    
- Unusual attendance.
    
- Pending verification.
    
- Attendance requiring correction.
    
- Employees with incomplete personnel records.
    
- Payroll batches awaiting preparation.
    
- Payroll batches returned by Finance.

The interface should prioritize exceptions.

**Suggested interface**

## Finance Manager

**Primary Responsibility:** Financial review, expenditure control, procurement approval, and payroll review.

**Realistic workflow: Purchase Requests**
1. Engineer or authorized employee identifies a material or service requirement.
    
2. Employee creates a Purchase Request with quantity, description, justification, and project reference.
    
3. PM reviews the operational necessity and endorses the request.
    
4. Finance reviews the budget and applicable financial information.
    
5. Finance approves or returns the request.
    
6. Authorized purchasing personnel proceed with the PO.
    
7. Delivery is recorded and supporting documentation is attached.

****Critical separation of duties****
Finance's role is not merely to click an Approve button.

It must be possible to distinguish:

- Requesting a purchase.
    
- Endorsing its operational necessity.
    
- Approving its financial availability.
    
- Issuing the purchase order.
    
- Receiving the goods.
    
- Recording the financial transaction.
    

The system should not automatically give one user all of these responsibilities.

**Suggested interface**
**Finance Review Center**
![[Pasted image 20261203230100.png]]
**Recommended sections:**

- Pending PR approvals.
    
- Pending payroll review.
    
- Budget change requests.
    
- Purchase orders.
    
- Project budget summaries.
    
- Returned financial records.
    
- Recent financial activity.



## Architect

**Primary Responsibility:** Architectural design, drawing preparation, technical coordination, and architectural review.

**Real-world responsibilities**: 
- Prepare architectural drawings.
    
- Maintain design revisions.
    
- Review technical submissions.
    
- Respond to architectural RFIs.
    
- Submit or review RFAs according to assigned authority.
    
- Coordinate design changes.
    
- Ensure the correct drawing revision is being used.
    
- Coordinate with Consultants and Engineers.

**Realistic workflow: Drawing revision**
1. Architect prepares a drawing.
    
2. Drawing is uploaded with its project, drawing number, and revision.
    
3. The applicable reviewer receives the submission.
    
4. Comments are recorded against the revision.
    
5. Architect revises the drawing.
    
6. The revised drawing is submitted.
    
7. The approved or issued version is identified.
    
8. Site Personnel and other authorized users receive access to the current applicable drawing.

**Important distinction**
Uploading a drawing is not the same as approving it.

A drawing's state should distinguish:

- Draft.
    
- Submitted.
    
- Under review.
    
- Returned for revision.
    
- Approved.
    
- Issued for construction, where applicable.
    
- Superseded.


The exact status set should be aligned with ORRA's actual document-control procedure.

**Suggested interface**
**Architect Design Workspace**
![[Pasted image 20261203230504.png]]
**Prioritize:**

- Drawing register.
    
- Latest revisions.
    
- Pending reviews.
    
- Markups and comments.
    
- Linked RFIs.
    
- Submission history.
    
- Related project files.
## Engineer

**Primary Responsibility:** Engineering coordination, technical verification, construction-related technical records, and issue resolution.

**Real-world responsibilities:**
- Review engineering drawings.
    
- Conduct site inspections and assessments.
    
- Identify technical issues.
    
- Create and respond to RFIs.
    
- Prepare engineering submissions.
    
- Evaluate corrective actions.
    
- Coordinate with Architects and Consultants.
    
- Monitor engineering-related work.
    
- Verify completed corrective work.

**Realistic workflow: Site inspection to verified correction**
1. Site Personnel reports a condition with a photo and location.
    
2. Engineer reviews the report.
    
3. Engineer determines the technical severity.
    
4. If necessary, Engineer creates an RFI.
    
5. Relevant reviewer provides clarification.
    
6. Engineer defines the corrective action.
    
7. Site Personnel performs the correction.
    
8. Engineer inspects the result.
    
9. Engineer records verification and closes the issue if authorized.

**Suggested interface**
**Engineering Workbench**
- Active technical issues.
    
- RFI register.
    
- Engineering submissions.
    
- Drawing revisions.
    
- Inspection records.
    
- Tasks requiring verification.
    
- Overdue technical actions.
## Project Manager

**Primary Responsibility:**
**Real-world responsibilities**
**Realistic workflow**
**Example**
**Suggested interface**

## Project Manager

**Primary Responsibility:**
**Real-world responsibilities**
**Realistic workflow**
**Example**
**Suggested interface**