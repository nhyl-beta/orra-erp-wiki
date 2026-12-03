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


## Engineer

**Primary Responsibility:** Engineering coordination, technical verification, construction-related technical records, and issue resolution.

**Real-world responsibilities**

- Review engineering drawings.
    
- Conduct site inspections and assessments.
    
- Identify technical issues.
    
- Create and respond to RFIs.
    
- Prepare engineering submissions.
    
- Evaluate corrective actions.
    
- Coordinate with Architects and Consultants.
    
- Monitor engineering-related work.
    
- Verify completed corrective work.

**Realistic workflow: Site Inspection to verified correction**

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

## Consultant

**Primary Responsibility:** Specialist technical review, professional advice, and assigned project submissions.

**Real-world responsibilities**

- Review assigned drawings and technical submissions.
    
- Provide professional comments.
    
- Respond to assigned RFIs.
    
- Review proposals and technical documentation.
    
- Submit recommendations or formal decisions within their authority.
    
- Coordinate with the Architect, Engineer, and PM.
    
- Maintain relevant professional records.

**Realistic workflow**

1. Consultant receives an assigned technical review.
    
2. Consultant opens the submitted document and its supporting references.
    
3. Consultant reviews the material.
    
4. Consultant records comments or a formal decision.
    
5. Consultant submits the response.
    
6. The responsible internal professional reviews the result.
    
7. PM monitors whether the next action has been completed.


**Critical security and usability consideration**

A Consultant should not see every project simply because they have a Consultant account.

Access must be scoped to their authorized project assignments and records.

The interface should make it clear:

- Which projects are assigned.
    
- Which documents are accessible.
    
- Which submissions require action.
    
- Which reviews are overdue.
    
- Which records have already been completed.


## Site Personnel

**Primary Responsibility:** 
Field execution, reporting, evidence capture, and assigned site activities.

This role requires particularly careful interface design because its environment is different from an office.

A site worker may be:

- Wearing gloves.
    
- Standing outdoors under direct sunlight.
    
- Using a smartphone.
    
- Working with limited internet connectivity.
    
- Moving between work areas.
    
- Taking photos while performing physical activities.
    
- Unfamiliar with complex document-management terminology.

**Realistic responsibilities**

- View assigned tasks.
    
- Record attendance.
    
- Submit daily site information where authorized.
    
- Upload progress photos.
    
- Report issues.
    
- Record completed work.
    
- Respond to assigned corrective actions.
    
- View relevant drawings and instructions.

**Realistic workflow: Daily site work**

1. Open My Work
    
    View the assigned activities for the day.
    
2. Check work instructions
    
    Open the relevant project task or drawing.
    
3. Perform assigned work
    
    Carry out the physical activity.
    
4. Record progress
    
    Upload a photo, select the task status, and enter a short note.
    
5. Report an issue if necessary
    
    Select the problem type, identify the location, and attach evidence.
    
6. Submit the update
    
    PM or Engineer receives the information.
    
7. Respond to follow-up
    
    Complete any corrective task assigned by the responsible professional.

**Suggested interface**
**Site Personnel Mobile Home**
![[Pasted image 20261203231855.png]]

The interface should be designed around a few large actions:

- My Tasks.
    
- Attendance.
    
- Report Issue.
    
- Upload Progress Photo.
    
- View Drawing.
    
- Daily Report.

Avoid exposing the entire enterprise navigation menu to a site worker on a small screen.
## **END-TO-END CONSTRUCTION WORKFLOWS**

### **Workflow 1: Project initiation and award**

This is where the project becomes an official operational record.

**Project initiation**

1. Management or the authorized company representative confirms the award.
    
2. Admin registers the project information.
    
3. Applicable NOA and contract records are attached.
    
4. PM is assigned.
    
5. PM establishes the project team and initial responsibilities.
    
6. Relevant Architect, Engineer, and Consultant assignments are established.
    
7. Project schedule and applicable milestones are recorded.
    
8. NTP is recorded when issued.
    
9. Project proceeds to the applicable execution stage.
    

**System requirements:**

- Project registration.
    
- Client information.
    
- Project team assignment.
    
- NOA and contract references.
    
- NTP record.
    
- Schedule and milestone management.
    
- Project status history.
    
- Document access control.
    

### **Workflow 2: Design and technical coordination**

**Design coordination**

1. Architect or Engineer prepares the technical document.
    
2. Document is registered under the appropriate project.
    
3. Assigned reviewer receives a submission notification.
    
4. Reviewer inspects the document.
    
5. Reviewer returns comments, approval, or a required revision.
    
6. Originating professional responds.
    
7. Current applicable revision is identified.
    
8. Relevant project participants receive the authorized document.
    

**System requirements:**

- Drawing register.
    
- Revision history.
    
- Submission log.
    
- Reviewer assignment.
    
- Markup and comments.
    
- Approval history.
    
- Superseded document identification.
    
- Notifications.
    

### **Workflow 3: RFI and RFA**

|Step|RFI|RFA|
|---|---|---|
|Initiation|Technical question|Formal approval request|
|Preparation|Engineer or authorized professional|Authorized submitting professional|
|Coordination|PM, as applicable|PM, as applicable|
|Review|Assigned technical recipient|Assigned approval authority|
|Result|Clarification or response|Approval decision|
|Follow-up|Resolve underlying question or issue|Implement approved conditions or revise|
|Closure|Verify resolution|Verify completion of required follow-up|

The UI should not combine RFI and RFA into one generic approval form. Their purpose, outcomes, and authority are different.

### **Workflow 4: Procurement and financial review**

The recommended process must preserve the distinction between operational necessity and financial authorization.

**PR → PO → Delivery**

1. Employee / Engineer — Creates PR.
    
2. PM — Reviews project necessity.
    
3. Finance — Reviews financial availability.
    
4. Authorized purchasing personnel — Issues PO.
    
5. Supplier — Delivers goods or services.
    
6. Authorized receiving personnel — Records delivery and supporting evidence.
    
7. Finance — Handles applicable financial recording and processing.
    

The identity of the person authorized to issue POs and verify deliveries must be confirmed with ORRA.

### **Workflow 5: Site execution and daily reporting**

A daily report should capture actual work performed, not merely serve as a generic text box.

Recommended fields:

- Project.
    
- Report date.
    
- Prepared by.
    
- Weather, if required.
    
- Work locations.
    
- Activities performed.
    
- Manpower or crew information.
    
- Equipment used.
    
- Materials received or consumed, where applicable.
    
- Work completed.
    
- Delays or obstructions.
    
- Safety or quality observations.
    
- Photos and supporting evidence.
    

The system should make it easy to create a report from the site while preserving structured information for management reporting.

### **Workflow 6: Issue and corrective action**

This workflow must distinguish three separate things:

1. The issue itself.
    
2. The corrective task.
    
3. The verification that the correction worked.
    

**Issue lifecycle**

1. Reported
    
    An employee identifies a problem.
    
2. Under assessment
    
    Engineer or authorized reviewer evaluates it.
    
3. Action assigned
    
    A responsible person receives corrective work.
    
4. In progress
    
    Work is being performed.
    
5. For verification
    
    The responsible professional checks the result.
    
6. Closed or reopened
    
    Close only after the appropriate verification; reopen when correction is insufficient.
    

### **Workflow 7: Project closeout**

The project must not become completed just because the PM changes a status field.

Closeout is a collection of evidence and required checks.

Possible closeout items:

- Completion inspection.
    
- Outstanding punch list.
    
- COC.
    
- As-built drawings.
    
- Final technical documentation.
    
- Warranties.
    
- Operation and maintenance manuals.
    
- Approved changes.
    
- Outstanding financial records.
    
- Handover documentation.
    
- Final project document index.
    

The exact mandatory items depend on the project type and ORRA's approved closeout procedure.

## **BRIDGING DIGITAL LITERACY GAPS**

### **The real problem: Different users have different digital working habits**

This is a critical requirement for Orra-ERP.

The company may have people who started their careers using paper forms, printed drawings, physical folders, and face-to-face coordination, alongside employees who are comfortable with smartphones, spreadsheets, online collaboration, and cloud applications.

However, **age must not be treated as a reliable measure of digital competence**.

An experienced senior Engineer may be highly capable with technical software but unfamiliar with workflow applications. A younger employee may be comfortable with smartphones but have little experience with formal document control.

Research on older workers identifies training access, confidence, organizational support, and workplace culture as important factors in digital inclusion. The OECD also distinguishes basic computer use from more advanced workplace ICT skills. These findings support a skills-based approach rather than assumptions based on birth year.

### **Design for working habits, not generations**

| User working pattern          | Common experience                           | Likely difficulty                                                | Design response                                             |
| ----------------------------- | ------------------------------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------- |
| Paper-first professional      | Printed plans, physical signatures, folders | Understanding where a digital record lives and how it progresses | Familiar document layouts, clear records, printable outputs |
| Office-computer user          | Email, spreadsheets, word processing        | Learning multiple modules and approval states                    | Consistent tables, forms, keyboard support                  |
| Smartphone-first user         | Messaging, photos, mobile applications      | Complex data entry and desktop-like interfaces                   | Large actions, photo-first reporting, simple navigation     |
| Advanced digital user         | Multiple systems, cloud collaboration       | Repetitive operations and poor data connectivity                 | Keyboard shortcuts, bulk actions, integrations, filters     |
| Mixed-experience professional | Comfortable with some tools but not others  | Uncertainty about unfamiliar processes                           | Contextual help, examples, guided workflows                 |
## **Five major digital adoption problems**

### **Problem 1 — Too many unfamiliar terms**

An employee may understand the real-world task but not the software terminology.

For example:

- They know they need to ask a question about a drawing.
    
- The system asks them to create an RFI.
    
- They are unsure what RFI means.
    
- They may accidentally submit the wrong type of record.
    

**Suggested solution: Plain-language labels with technical terminology preserved.**
![[Pasted image 20261203232321.png]]

The acronym remains visible so professionals learn the terminology over time.

### **Problem 2 — Users do not know what to do next**

A typical enterprise system might show:

- Draft.
    
- Pending.
    
- Under review.
    
- Returned.
    
- Approved.
    

But a less experienced user may not understand what action is expected.

**Suggested solution: Status plus next-action explanation.**
![[Pasted image 20261203232337.png]]
The important point is that the interface communicates the next human action, not just a status label.

### **Problem 3 — Fear of making mistakes**

In construction, an incorrect submission can have serious consequences.

A user may hesitate to upload a document or submit a request because they are unsure whether the action is reversible.

**Suggested solution: Save drafts, previews, and confirmation steps.**

Every consequential form should have:

1. Save Draft.
    
2. Review Information.
    
3. Submit.
    
4. Confirmation.
    
5. Clear indication of what happens next.
    

For financial and legal operations, show the exact amount, recipient, document, and decision before the user confirms.

This aligns with WCAG 2.2's error-prevention requirements for financial, legal, and data-changing actions.

### **Problem 4 — Complex navigation**

A system with 20 modules and numerous nested pages can become overwhelming.

Users should not need to memorize:

- Which menu contains an RFI.
    
- Which page contains the drawing register.
    
- Which dashboard contains their assigned tasks.
    
- Where to find an approval request.
    

**Suggested solution: Role-based Home and My Work.**

Every role should open a personalized workspace containing:

- Work requiring attention.
    
- Recent activity.
    
- Relevant project records.
    
- Frequently used actions.
    
- Clear access to the complete module navigation.
    

### **Problem 5 — Insufficient training and support**

A system may be technically correct but fail because employees do not know how to use it.

**Suggested solution: Progressive onboarding.**

Do not force every employee to complete a lengthy course before using the system.

Teach the relevant action when it is needed.

Examples:

- When opening the RFI module for the first time, show how to submit an RFI.
    
- When uploading a drawing, explain revision and status fields.
    
- When reviewing a purchase request, explain the difference between endorsement and financial approval.
    
- When submitting attendance, explain what happens when the location check fails.
    

## **Recommended digital literacy strategy**
**Level 1 — Basic operation**

Beginner

- Log in.
    
- Open My Work.
    
- Read notifications.
    
- Open a record.
    
- Upload a photo.
    
- Submit a simple form.
    

**Level 2 — Daily workflow**

Intermediate

- Create and update tasks.
    
- Submit reports.
    
- Review assigned documents.
    
- Respond to requests.
    
- Follow approval statuses.
    

**Level 3 — Professional operations**

Advanced

- Manage project records.
    
- Perform formal technical reviews.
    
- Manage revisions.
    
- Review financial information.
    
- Handle complex workflow coordination.
    

**Level 4 — Management and administration**

Specialized

- Monitor company performance.
    
- Configure authorized workflows.
    
- Maintain user access.
    
- Analyze operational reports.
    
- Review audit history.
### **Training recommendations**

|Training method|Application|
|---|---|
|Guided walkthrough|First-time introduction to a module|
|Short video tutorial|Demonstrate one specific operation|
|Printable quick-reference guide|Useful for office and site personnel|
|In-app explanations|Explain unfamiliar fields and statuses|
|Practice environment|Allow employees to learn without changing production records|
|Department champion|A trained employee helps colleagues|
|On-demand help|Explain the current screen and action|
|Feedback sessions|Identify where actual employees struggle|

### **Recommended onboarding approach by role**

|Role|First thing to learn|Second thing to learn|
|---|---|---|
|Owner|Portfolio overview|Reviewing high-level decisions|
|Admin|Project and document records|Administrative checkpoints|
|IT Designer|User and role administration|Troubleshooting access|
|PM|My Work and project overview|Coordination and approval tracking|
|HR|Employee records|Attendance and payroll preparation|
|Finance|Financial review queue|PR, PO, and payroll review|
|Architect|Drawing register|Revisions and submissions|
|Engineer|Technical issues|RFIs and corrective verification|
|Consultant|Assigned reviews|Technical responses|
|Site Personnel|My Work|Photos and issue reporting|

**Success should be measured by task completion and error rates, not by how quickly someone can navigate the interface.**

# **UI/UX BENCHMARKING AND APPLICATION TO ORRA-ERP**

## **What Orra-ERP should learn from Procore, Autodesk, and monday.com**

These products solve different parts of the construction-management problem.

They should not be copied wholesale. Their strongest interaction patterns should be adapted to ORRA's actual workflow, workforce, and technical capabilities.

[Integrations — BIMLauncher](https://images.openai.com/static-rsc-4/KpX276V2fLE8XSn8dGxYC5mbrYEDpoE6XMysP2MTMFtRxK9H0ek3ta-jAxMXVJW4l_ZhXOfb0C0kXYqjTx1S7vjO2vODbTn064U1w-BWR2NK9Krf-GEc-AjXVCMV-pDt29SQvYHif1MZMuwhJq6avQFAnkCXv0O58rqjTmYrRdc?purpose=inline)

**Procore**

Best reference for construction execution, field reporting, RFIs, submittals, drawings, and accountability.

[Official Procore project management features](https://www.procore.com/project-management?utm_source=chatgpt.com) · [Procore product tour](https://www.procore.com/en-sg/video-tour?utm_source=chatgpt.com)

[Autodesk Build 550 Cloud – 3DTECH](https://images.openai.com/static-rsc-4/5bDlIHqjMdG-B8QoYvxQnQILPpTHnqxZDjniXF9eL16HLUhS2cC1ZqAH3-3eZ3b9ib3FuNLW6-YbtILvDW-rLfwuzeTNZWp-gZVby2yR9gHEI48wgN20Kqpa8PEZsKHBY_l1HJxw44v4muH0winrc-4aYx9xM1JCZpD-f3RNAXA?purpose=inline)

**Autodesk Construction Cloud**

Best reference for document control, drawing revisions, markups, technical coordination, and centralized project information.

[Autodesk Build overview](https://help.autodesk.com/cloudhelp/ENG/Build-About/files/What_is_Build.html?utm_source=chatgpt.com) · [Autodesk Build onboarding](https://construction.autodesk.com/resources/autodesk-build/onboarding-to-autodesk-build/?utm_source=chatgpt.com)

[How to use monday.com: Step by step to create your first board](https://images.openai.com/static-rsc-4/ubegDf_D0Pw-Jjpw4l60XdFLEvfEGey9jOK-RjhAq8Z25LLn_Zy41A8ZOrfsKArd_8w4OtxLC22KZWn-xHsGIsoeVY8k-fGnuyU4hE34hRMUTeeRPjwI8ugfa3X0Irz6LdTEqWgzlwjQHiu33Z4reC1JzWaXcs5glpxZJWV9aaM?purpose=inline)

**monday.com**

Best reference for approachable work boards, simple visual status, multiple views, customizable workflows, and guided request forms.

[monday.com introduction](https://support.monday.com/hc/en-us/articles/115005310945-Introduction-to-monday-com?utm_source=chatgpt.com) · [Board views](https://support.monday.com/hc/en-us/articles/360001267945-The-board-views?utm_source=chatgpt.com)

### **Comparative analysis**

|UX capability|Procore|Autodesk Build|monday.com|Recommended for Orra|
|---|---|---|---|---|
|Construction-specific workflows|Excellent reference|Excellent reference|Generic workflows|Procore|
|Technical drawings|Strong|Very strong|Limited|Autodesk|
|RFI management|Strong|Strong|Requires customization|Procore / Autodesk|
|Revision control|Strong|Strong|Requires customization|Autodesk|
|Field reporting|Strong|Strong|Can be adapted|Procore|
|Visual work boards|Available through task-oriented tools|Available through project tools|Excellent reference|monday.com|
|Simplified forms|Construction-specific forms|Construction-specific forms|Excellent reference|monday.com|
|Multi-view records|Strong|Strong|Excellent reference|monday.com|
|Project portfolio visibility|Strong|Strong|Flexible|Combined approach|
|Complex construction relationships|Strong|Strong|Requires customization|Procore / Autodesk|

Sources: Official Procore feature descriptions, Autodesk Build documentation, and monday.com board documentation.

**UX Pattern 1 — Construction project home**
![[Pasted image 20261203232520.png]]
![[Pasted image 20261203232527.png]]
![[Pasted image 20261203232533.png]]

### **What the interaction does**

When a PM opens a project, the application immediately displays:

- Current project status.
    
- Outstanding RFIs.
    
- Pending submittals.
    
- Open issues.
    
- Upcoming milestones.
    
- Recent site activity.
    
- Important documents.
    

Instead of navigating through each module, the PM sees a connected overview.

### **How to apply this to Orra**

Build a **Project Overview** page with five primary areas:

1. Project identity and lifecycle.
    
2. Project health and schedule.
    
3. Work requiring attention.
    
4. Technical coordination.
    
5. Recent project activity.
    

The overview should use real records from existing APIs.

A dashboard should not fabricate data to make a project appear more complete.

**UI/UX DESIGN DIRECTION AND RECOMMENDED PRODUCT PATTERNS**
## **The overall UI/UX direction for Orra-ERP**

The recommended direction is to combine the strongest interaction patterns of three established platforms:

![[Pasted image 20261203232650.png]]

**Procore** **— Operational construction workflows**

Borrow its project-centered approach, construction records, field reporting, RFIs, submittals, and issue coordination.

![[Pasted image 20261203232700.png]]

**Autodesk Construction Cloud** **— Technical document management**

Borrow its drawing-oriented workspace, document revisions, technical reviews, markups, and traceable document relationships.

![[Pasted image 20261203232709.png]]

**monday.com** **— Work visibility and usability**

Borrow its intuitive Boards, visual statuses, task ownership, simple updates, filters, and flexible views.

The recommendation is not to copy any of these products wholesale.

Instead, combine them into a unified product:

|Platform|What Orra-ERP should adopt|What it should avoid copying blindly|
|---|---|---|
|Procore|Project-centered workflows, field operations, RFIs, daily logs, issues|Exposing too many construction modules to every user|
|Autodesk|Drawing register, revision history, document review, technical markups|Making ordinary tasks feel like complex CAD operations|
|monday.com|Boards, List views, status indicators, ownership, visual workflow|Treating every construction record as a generic task|

**Recommended design philosophy:**

- Procore for construction operations.
    
- Autodesk for technical information.
    
- monday.com for work interaction.
    
- Orra-ERP's own business rules for approvals, accountability, and company-specific processes.

## **The proposed application layout**

The system should have a consistent layout across all roles.
![[Pasted image 20261203232726.png]]

### **Global layout**

| Area                | Purpose                                                         |
| ------------------- | --------------------------------------------------------------- |
| Left sidebar        | Main navigation and module access                               |
| Top header          | Search, notifications, user profile, current context            |
| Page header         | Current page, description, breadcrumbs, primary action          |
| Main content        | Tables, Boards, reports, forms, and project information         |
| Context panel       | Related information, activity, assigned users, and next actions |
| Notification center | Events requiring attention                                      |
### **Recommended sidebar structure**

This is a proposed information architecture, not a request to add all these modules immediately.

ORRA-ERP
│
├── Home
│
├── MY WORK
│   ├── My Tasks
│   ├── My Approvals
│   ├── My Reviews
│   └── My Submissions
│
├── PROJECTS
│   ├── Project Directory
│   ├── Project Overview
│   ├── Schedule & Milestones
│   └── Project Reports
│
├── CONSTRUCTION OPERATIONS
│   ├── Tasks
│   ├── Daily Site Reports
│   ├── Issues
│   ├── Inspections
│   └── Meetings
│
├── TECHNICAL DOCUMENTS
│   ├── Document Register
│   ├── Drawings
│   ├── Revisions
│   ├── Transmittals
│   ├── RFIs
│   └── RFAs / Submittals
│
├── PROCUREMENT & FINANCE
│   ├── Purchase Requests
│   ├── Purchase Orders
│   ├── Deliveries
│   ├── Budget Changes
│   └── Payroll Review
│
├── HUMAN RESOURCES
│   ├── Employees
│   ├── Attendance
│   └── Payroll Preparation
│
├── REPORTS
│   ├── Project Reports
│   ├── Workforce Reports
│   └── Management Reports
│
└── ADMINISTRATION
    ├── Users & Roles
    ├── Company Records
    ├── Audit History
    └── System Settings

The actual visible navigation should be filtered by role and authorization. A role should not receive a module merely because it appears in the global architecture.

### **Three levels of navigation**

I recommend three navigation levels:

1. **Company level:** Find projects, company records, and management information.
    
2. **Project level:** Work with a specific project's schedule, tasks, documents, issues, and finances.
    
3. **Record level:** Work with one particular task, RFI, document, or purchase request.
    

This prevents users from losing their place when switching between projects and records.

## **My Work — The most important shared interface**

High-priority recommendation

The My Work page should be the primary operational entry point for most employees.

Instead of asking users to understand the entire application, show them the work they are expected to perform.

![[Pasted image 20261203232817.png]]

### **Recommended My Work views**

|View|Intended use|
|---|---|
|List|Detailed work with searchable rows|
|Board|Visual movement between workflow stages|
|Calendar|Deadlines and scheduled work|
|Timeline|Work duration and dependencies, where supported|

Do not make every view a separate task database. They must represent the same underlying work records.

This is especially important given the existing My Work List/Board implementation.

**Recommended Board columns**

MY WORK

┌──────────────┐ ┌──────────────┐ ┌──────────────┐
│ TO DO              │ │ IN PROGRESS  │ │     IN REVIEW    │
│                          │ │                         │ │                          │
│ Review RFI        │ │      Site report  │ │  Drawing Rev2 │
│ Submit DSR      │ │     Issue #018   │ │      PR-023       │
│                          │ │                         │ │                          │
└──────────────┘ └──────────────┘ └──────────────┘

┌──────────────┐ ┌──────────────┐
│ COMPLETED    │ │ BLOCKED      │
│              │ │              │
│ DSR #041     │ │ Material     │
│ Task #122    │ │ clarification│
└──────────────┘ └──────────────┘

**Task card design**
![[Pasted image 20261203232945.png]]

Every card should show:

- Task title.
    
- Project reference.
    
- Current status.
    
- Responsible person.
    
- Due date.
    
- Priority, if applicable.
    
- Related record type.
    
- Warning when overdue.
    

Clicking the card should open its details without losing the user's current Board or List context.

### **Important interaction: Do not make every task status manually editable**

A user should not be able to mark an RFI as approved just because the task is completed.

The task and the underlying business record have different states.

For example:

- An Engineer may complete the task of reviewing an RFI.
    
- The RFI itself may remain awaiting a formal response.
    
- The review task can be completed without the RFI being closed.
    

**Recommendation:** Keep task status and business-record status separate, but show their relationship.

## **Project Overview — One place to understand the project**

High-priority recommendation

A project should have a dedicated operational workspace.

![[Pasted image 20261203233010.png]]
![[Pasted image 20261203233030.png]]

### **Project tabs**

I recommend these project-level sections:

- Overview
    
- Schedule
    
- Tasks
    
- Documents
    
- Drawings
    
- RFIs and RFAs
    
- Issues
    
- Daily Reports
    
- Procurement
    
- Team
    
- Reports
    
- Activity
    

Some sections should only appear for projects where the associated service or process applies.

### **Project context must persist**

If an Engineer opens an RFI from Project A, then returns to the project, the application should preserve:

- The selected project.
    
- The active tab.
    
- Applied filters.
    
- Search terms, where practical.
    
- The user's navigation context.
    

This makes the application feel coherent rather than like a collection of unrelated pages.

## **Document Management — Apply Autodesk's approach**

High-priority recommendation

Document management is particularly important for a construction organization because drawings, contracts, specifications, and reports are not just attachments.

They are controlled project information.

![[Pasted image 20261203233150.png]]
![[Pasted image 20261203233157.png]]
![[Pasted image 20261203233203.png]]

### **Recommended document register**

| Column          | Purpose                                      |
| --------------- | -------------------------------------------- |
| Document number | Unique document reference                    |
| Document title  | Human-readable name                          |
| Project         | Related project                              |
| Document type   | Drawing, contract, report, etc.              |
| Revision        | Current revision                             |
| Status          | Draft, submitted, approved, superseded, etc. |
| Discipline      | Architectural, structural, electrical, etc.  |
| Prepared by     | Document originator                          |
| Review date     | Relevant review date                         |
| Last updated    | Most recent modification                     |

### **Recommended interactions**

**A. Preview before download**

When a user clicks a document, open a preview panel or document viewer.

Show:

- File preview.
    
- Document metadata.
    
- Revision information.
    
- Current status.
    
- Related records.
    
- Permissions.
    
- Activity history.
    

**B. Revision comparison**

A user should be able to see that Revision 2 replaced Revision 1 and understand what changed.

Do not overwrite the previous file when a new revision is uploaded.

**C. Related record navigation**

A drawing should be linked to:

- Its related RFI.
    
- Relevant RFA.
    
- Applicable issue.
    
- Associated task.
    
- Related transmittal.
    

**D. Clear version indicators**
![[Pasted image 20261203233227.png]]
### **Important construction-specific behavior**

A Site Personnel user should not accidentally use a superseded drawing.

The document viewer should prominently identify the current applicable revision and warn when an older revision is opened.

The system should preserve historical access according to the user's permissions and approved document-retention policy.

**ADDITIONAL INTERACTION PATTERNS TO ADOPT**
## **Workflow details and approval interfaces**

The biggest usability problem in many business applications is that users are presented with records but not the context needed to make a decision.

An approval interface should answer:

- What am I reviewing?
    
- Who submitted it?
    
- Why was it submitted?
    
- What supporting information exists?
    
- What happens if I approve?
    
- What happens if I reject or return it?

**Recommended approval detail layout**![[Pasted image 20261203233258.png]]

Recommended structure:
![[Pasted image 20261203233312.png]]

### **Approval interaction rules**

1. Approval and rejection must be explicit actions.
    
2. Returning a record should require a reason.
    
3. The responsible next user must be identified.
    
4. The previous decision must remain in the audit history.
    
5. A user must not approve a record outside their authorization.
    
6. A completed approval must not silently change the underlying document.
    
7. Financial and legally significant actions should have an appropriate confirmation step.

### **Use progressive disclosure**

Do not show every technical field immediately.

For example, an Engineer reviewing a simple site issue should initially see:

- Issue description.
    
- Project and location.
    
- Photos.
    
- Assigned person.
    
- Priority.
    
- Current status.
    

Advanced fields such as detailed classifications, linked revisions, and technical references can be available under expandable sections.

This helps experienced professionals retain detailed control while keeping ordinary operations understandable.

## **Activity timeline — Show the complete history of work**

High-priority recommendation

A construction record should have a readable history.

For example, an RFI should not only show its current status. It should show how it reached that status.

![[Pasted image 20261203233344.png]]

### **Recommended activity timeline**

**RFI-001 · Activity**

1. **Submitted**
    
    December 1 · 9:15 AM · Engineer
    
    Foundation detail clarification submitted with drawing reference.
    
2. **Assigned for review**
    
    December 1 · 9:18 AM · Workflow
    
    Assigned to Consultant.
    
3. **Viewed**
    
    December 1 · 2:40 PM · Consultant
    
    Record opened for review.
    
4. **Response submitted**
    
    December 2 · 11:20 AM · Consultant
    
    Technical clarification attached.
    
5. **Awaiting internal follow-up**
    
    December 2 · 11:21 AM · Workflow
    
    Engineer notified.
    

### **What should appear in the timeline?**

- Record creation.
    
- Assignment changes.
    
- Status changes.
    
- Submissions.
    
- Review comments.
    
- Approvals and returns.
    
- Document revisions.
    
- Attachments.
    
- Relevant system-generated events.
    

Do not treat every page view as a meaningful business event. Audit logs and user-facing activity feeds serve different purposes.

## **Notifications — Adopt actionable notifications**

Notifications should not merely announce that something happened.

They should tell users what happened and what they can do about it.

![[Pasted image 20261203233408.png]]

### **Recommended notification structure**

|Element|Example|
|---|---|
|Event|New review assigned|
|Record|RFA-014|
|Project|Commercial Building|
|Sender|Project Manager|
|Required action|Review and submit decision|
|Deadline|December 5|
|Link|Open RFA-014|

### **Notification categories**

1. **Action required:** The user must do something.
    
2. **Information:** The user needs to know about an event.
    
3. **Warning:** A deadline, dependency, or potential problem needs attention.
    
4. **Completion:** An assigned process has finished.
    

### **Recommended notification behavior**

- Clicking an actionable notification opens the relevant record.
    
- Notifications are marked read independently of whether the task is completed.
    
- Users can distinguish overdue items from ordinary updates.
    
- Repeated system events should be consolidated where practical.
    
- Critical notifications must not depend solely on a small badge count.
    
- Notification delivery must respect user permissions.
    

### **Avoid notification overload**

A PM responsible for 10 projects should not receive a separate notification for every minor update made by every employee.

Instead, use summaries and escalation rules.

Example:

- Immediate: A critical issue was reported.
    
- Immediate: A high-priority approval needs action.
    
- Daily digest: Routine task updates.
    
- Weekly digest: Project progress and outstanding matters.
    

These frequencies are proposed defaults and should be configurable according to company policy.

## **Global search — Make information discoverable**

Construction employees often remember a document number, project name, employee name, or issue description rather than the module containing the record.

The application should support a unified search experience.![[Pasted image 20261203233432.png]]

### **Recommended search behavior**

A search for `STR-001` should be able to identify:

- Drawing STR-001.
    
- Its revisions.
    
- Related RFIs.
    
- Related tasks.
    
- Associated project.
    
- Relevant transmittals.
    

A search for `Foundation delay` should be able to identify relevant records using supported text search.

### **Search filters**

- Projects.
    
- Documents.
    
- Drawings.
    
- Tasks.
    
- RFIs.
    
- RFAs.
    
- Issues.
    
- Employees.
    
- Purchase requests.
    

### **Important security rule**

Search results must respect authorization.

A Consultant must not discover confidential projects or restricted files simply by searching their names.

The same applies to previews, metadata, result counts, and linked records.

## **Forms — Make data entry familiar**

Many Orra-ERP operations involve forms. A form should not feel like filling out an unfamiliar government application.

![[Pasted image 20261203233450.png]]

### **Recommended form structure**

1. Form title and purpose.
    
2. Project and record identification.
    
3. Required information.
    
4. Supporting documents.
    
5. Review section.
    
6. Submission action.
    

### **Example: Site issue submission**

![[Pasted image 20261203233504.png]]

### **Form design requirements**

- Use clear field labels.
    
- Explain technical fields with short descriptions.
    
- Distinguish required and optional information.
    
- Validate fields before submission.
    
- Preserve drafts.
    
- Avoid clearing the form after validation errors.
    
- Allow file previews before uploading.
    
- Display specific error messages.
    
- Group advanced information under expandable sections.
    
- Use appropriate input types on mobile.
    

### **Important recommendation: Never rely on placeholders as labels**

A field containing only `Enter project name` is not sufficiently accessible.

The label should remain visible after the user enters a value.

# **ROLE-SPECIFIC UX AND RESPONSIVE DESIGN**

## **Desktop and mobile should support different working environments**

The system should not simply shrink the desktop interface to fit a phone.

Different employees use the system in different environments.

**Desktop**

Management, coordination, technical review, administration and detailed records.

**Mobile**

Attendance, photos, daily reports, task updates and field issues.

### **Recommended responsive behavior**

| Feature           | Desktop                       | Mobile                                      |
| ----------------- | ----------------------------- | ------------------------------------------- |
| Sidebar           | Persistent navigation         | Compact navigation / drawer                 |
| Project dashboard | Multi-column                  | Stacked sections                            |
| Task Board        | Multiple columns              | Single-column cards or horizontal scrolling |
| Document register | Full data table               | Simplified list with detail view            |
| Document viewer   | Larger preview and metadata   | Full-screen preview                         |
| Forms             | Grouped multi-column fields   | Single-column forms                         |
| Photo upload      | File picker and drag-and-drop | Camera and gallery                          |
| Approvals         | Detailed review panel         | Focused decision screen                     |
| Search            | Global search bar             | Expandable search                           |
| Notifications     | Notification panel            | Mobile inbox                                |
## **Site-first interactions**

Site Personnel need the least complicated experience possible.
![[Pasted image 20261203233553.png]]![[Pasted image 20261203233600.png]]![[Pasted image 20261203233606.png]]

### **Quick-action home**

The mobile home should prioritize the following:
![[Pasted image 20261203233622.png]]

### **Offline and poor-connectivity handling**

This is especially important for construction sites.

The system should consider:

- Temporary network loss.
    
- Failed uploads.
    
- Large photo files.
    
- Interrupted form submissions.
    
- Delayed synchronization.
    
- Duplicate submissions.
    

Recommended behavior:

1. Let users prepare a draft locally when supported.
    
2. Indicate whether information is saved locally or on the server.
    
3. Queue eligible uploads.
    
4. Retry failed uploads safely.
    
5. Prevent duplicate record creation.
    
6. Show a clear synchronization state.
    
7. Do not claim an action has been submitted until the server confirms it.
    

A site worker should never believe a report was successfully submitted when it exists only on the phone.

# **DESIGN SYSTEM AND ACCESSIBILITY**
## **Visual design principles**

I recommend a restrained, professional enterprise visual language.

The system should look like a construction operations platform rather than a consumer social application.

![[Pasted image 20261203233653.png]]

### **Recommended visual direction**

|Element|Recommendation|
|---|---|
|Main background|Neutral light gray or off-white|
|Content surfaces|White|
|Primary accent|Restrained blue|
|Text|High-contrast dark gray|
|Secondary text|Readable medium gray|
|Borders|Subtle neutral borders|
|Cards|Minimal borders, consistent spacing|
|Shadows|Very subtle|
|Icons|Consistent Lucide-style line icons|
|Typography|Readable modern sans-serif|
|Status colors|Consistent and meaningful|

### **Status color conventions**

|Status meaning|Recommended visual|
|---|---|
|Completed / approved|Green|
|In progress|Blue|
|Waiting / pending|Amber|
|Rejected / blocked|Red|
|Draft / inactive|Neutral gray|

Color must never be the only way to communicate a status. Always include text or an appropriate icon.

### **Avoid excessive visual complexity**

Do not use:

- Too many gradients.
    
- Too many colored cards.
    
- Excessively rounded containers.
    
- Different button styles on every module.
    
- Multiple competing primary actions.
    
- Decorative charts that do not help a decision.
    
- Tiny text in dense tables.
    
- Status colors with inconsistent meanings.
    

The system should look consistent whether the user opens HR, Finance, Projects, or Documents.

## **Accessibility requirements**

Use WCAG 2.2 AA as the recommended accessibility target.

Relevant requirements include:

- Sufficient text contrast.
    
- Keyboard-accessible controls.
    
- Visible focus indicators.
    
- Proper labels for inputs.
    
- Logical heading structure.
    
- Accessible error messages.
    
- Adequate target sizes.
    
- Responsive zoom and reflow.
    
- Alternatives to color-only status indicators.

![[Pasted image 20261203233724.png]]

### **Specific recommendations for varying digital literacy**

|Difficulty|UX solution|
|---|---|
|Small text|Allow browser zoom and use readable default sizing|
|Difficulty distinguishing colors|Add text labels and icons|
|Unfamiliar technical terms|Contextual definitions|
|Difficulty navigating|Consistent sidebar and breadcrumbs|
|Difficulty entering data|Clear field labels and examples|
|Fear of mistakes|Drafts and review-before-submit|
|Difficulty understanding status|Explain what happens next|
|Mobile interaction challenges|Large touch targets|
|Difficulty reading long instructions|Short, progressive guidance|

**Additional recommendation:** Offer an optional simplified interface density setting.

- Comfortable: More spacing, fewer visible controls, larger labels.
    
- Compact: More rows, more information, optimized for experienced users.
    

This should change presentation, not remove business functionality or security controls.

# **AI-DRIVEN ASSISTANCE AND DECISION SUPPORT**

## **How AI should be integrated into Orra-ERP**

AI should assist employees in understanding information and completing work, not replace professional judgment or established approval authority.

The system's AI capabilities should be connected to actual project records, business rules, and permissions.

This is especially important for construction because a seemingly small error in a technical document, schedule, or purchase request can have significant consequences.

### **Recommended AI capabilities**

|Capability|What AI should do|Human responsibility|
|---|---|---|
|Proposal validation|Identify missing requirements and inconsistencies|Professional reviews findings|
|Document analysis|Extract relevant information and identify discrepancies|User verifies extracted information|
|Requirement generation|Convert approved business inputs into structured requirements|Authorized person confirms requirements|
|Workflow assistance|Identify missing steps and possible bottlenecks|Assigned person takes action|
|Issue resolution|Suggest possible corrective actions based on available records|Engineer or authorized professional decides|
|Impact awareness|Identify potential schedule, cost, and operational impacts|PM and relevant professionals assess|
|Document search|Find relevant records and explain their contents|User verifies source documents|
|Report generation|Summarize project activity and exceptions|PM or authorized manager validates report|

## **AI should understand the construction workflow**

A generic chatbot that can answer questions about construction is not sufficient.

AI should understand the relationships between Orra-ERP records.

For example:

An employee asks:

> Why is the foundation activity delayed?

A useful response should identify:

1. The affected project task.
    
2. The current task owner.
    
3. Related issues.
    
4. Relevant RFIs.
    
5. Pending technical responses.
    
6. Related drawing revisions.
    
7. Possible schedule consequences.
    
8. The records supporting its explanation.
    

The AI must distinguish verified facts from possible explanations.

### **Recommended AI response interface**
![[Pasted image 20261203233757.png]]

### **AI interaction rules**

AI must:

- Cite the underlying Orra-ERP records it used.
    
- Respect the current user's access permissions.
    
- Indicate when information is incomplete.
    
- Distinguish suggestions from approved decisions.
    
- Avoid inventing missing project information.
    
- Avoid changing project records without an authorized action.
    
- Preserve the original record when proposing a correction.
    
- Record AI-assisted actions appropriately in the audit trail.
    

### **AI should not automatically perform these actions**

- Approve drawings.
    
- Certify engineering work.
    
- Approve payroll.
    
- Approve financial transactions.
    
- Issue a construction instruction.
    
- Close an inspection.
    
- Change a project contract.
    
- Override an authorized professional's decision.
    

AI can prepare, analyze, compare, and recommend. The appropriate human remains responsible for the decision.

## **AI should reduce the digital literacy barrier**

AI can also function as a contextual assistant.

A user unfamiliar with the system could ask:

- "How do I report a problem on site?"
    
- "What is an RFI?"
    
- "Who needs to review this purchase request?"
    
- "Why was my submission returned?"
    
- "Where can I find the latest structural drawing?"
    
- "What am I supposed to do next?"
    

Instead of requiring the employee to read a large manual, AI can explain the current operation using the actual workflow.

However, it must not become the only way to use the application.

Every AI-assisted action should have an understandable conventional interface.

**Recommendation:** Provide contextual AI help as an optional assistant accessible from the current page, with answers grounded in the user's authorized records and official system instructions.

# **BUSINESS PROCESS AND DATA RELATIONSHIPS**

## **The underlying system should follow business relationships**

A common problem in ERP development is creating modules independently without properly connecting their records.

For Orra-ERP, the same project should connect operational, technical, financial, and workforce information.

### **Recommended business relationship model**
![[Pasted image 20261203233834.png]]
This does not mean every record must be owned by a project. Employee records, for example, are organizational records that can be referenced by multiple projects.

The objective is to maintain meaningful relationships between business records.

## **Important entity relationships**

|Business entity|Relationship|
|---|---|
|Project|Has assigned project team members|
|Project|Has tasks and milestones|
|Project|Has technical documents|
|Document|Has revisions|
|Document|Can be related to RFIs, RFAs, and issues|
|RFI|Has a submitting party and assigned recipient|
|RFA|Has a submitting party and approval authority|
|Issue|Can generate corrective tasks|
|Task|Has an assignee and project context|
|PR|Has a project reference and review history|
|PO|Can reference an approved PR|
|Delivery|Can reference a PO|
|Employee|Can participate in multiple projects|
|Employee|Can have attendance and employment records|
|Payroll batch|Contains relevant payroll records|
|Workflow record|Has a status history and audit trail|

### **Keep the different types of status separate**

This is a particularly important developer requirement.

Consider the following:

|Object|Example state|
|---|---|
|Task|Completed|
|RFI|Awaiting response|
|Document|Approved|
|Issue|For verification|
|Project|Active|
|Payroll batch|Finance approved|

These states describe different things.

Do not create one universal status enum and reuse it for all entities merely because the words look similar.

### **Project lifecycle should not control every record**

A project becoming completed should not automatically erase or close:

- Unresolved RFIs.
    
- Pending financial records.
    
- Open document reviews.
    
- Outstanding issues.
    
- Required handover records.
    

Instead, the system should check the applicable closeout conditions and show outstanding items.

Any exception or waiver should have an authorized decision and an audit record.

# **DECISION SUPPORT AND MANAGEMENT VISIBILITY**

## **Dashboards should answer business questions**

A dashboard should not exist merely to display charts.

Each dashboard should help a user decide what needs attention.

|Role|Primary dashboard question|
|---|---|
|Owner|Which projects require management attention?|
|Admin|Which administrative records need completion?|
|IT Designer|Which users or system functions need attention?|
|PM|What is preventing project delivery?|
|HR|Which employee and payroll records require action?|
|Finance|Which financial requests need review?|
|Architect|Which drawings or submissions require attention?|
|Engineer|Which technical issues need assessment or verification?|
|Consultant|Which assigned reviews are outstanding?|
|Site Personnel|What work must I perform today?|

## **Recommended dashboard metrics**

### **Project management**

- Active projects.
    
- Projects approaching deadlines.
    
- Overdue milestones.
    
- Overdue tasks.
    
- Open issues.
    
- Pending RFIs.
    
- Pending RFAs.
    
- Unresolved project risks.
    

### **Technical operations**

- Documents awaiting review.
    
- Drawings awaiting revision.
    
- Outstanding RFIs.
    
- Outstanding RFAs.
    
- Issues awaiting verification.
    
- Superseded drawings accessed.
    
- Technical submissions overdue.
    

### **Financial operations**

- Pending purchase requests.
    
- Pending purchase orders.
    
- Budget changes awaiting review.
    
- Payroll batches awaiting review.
    
- Project budget variance, if reliable budget data is available.
    

### **42.4 Human resources**

- Active employees.
    
- Attendance exceptions.
    
- Missing attendance.
    
- Incomplete personnel records.
    
- Payroll batches awaiting preparation.
    

### **42.5 Avoid misleading performance metrics**

For example, a project with 90% task completion is not necessarily 90% physically complete.

A completed task count should not automatically be represented as construction progress.

Similarly, the number of closed issues does not necessarily indicate construction quality.

Each metric must have a clear definition, source, calculation method, and reporting period.

# **IMPLEMENTATION PRIORITIES**

## **What should be improved first?**

I recommend prioritizing work according to business value, adoption impact, and dependency.

**Priority 1 — Operational foundation**

Critical

- Reliable role and permission enforcement.
    
- Consistent project context.
    
- My Work.
    
- Tasks and assignments.
    
- Record ownership.
    
- Status and audit history.
    
- Actionable notifications.
    

**Priority 2 — Construction workflows**

High

- Project Overview.
    
- Schedule and milestones.
    
- RFI and RFA coordination.
    
- Issue management.
    
- Daily site reports.
    
- Technical document register.
    
- Drawing revision management.
    

**Priority 3 — Financial and workforce coordination**

High

- Employee records.
    
- Attendance exceptions.
    
- Payroll review.
    
- PR and PO workflows.
    
- Project-related financial visibility.
    

**Priority 4 — Decision support**

Medium

- Management dashboards.
    
- Impact awareness.
    
- AI-assisted document analysis.
    
- AI proposal validation.
    
- Operational reporting.
    

**Priority 5 — Advanced capabilities**

Future

- Approved Google Drive integration.
    
- Advanced drawing comparison.
    
- Extended mobile/offline workflows.
    
- Advanced analytics.
    
- Additional approved financial integrations.
    

These are recommended priorities, not a declaration that every earlier phase has already been completed.

## **Recommended implementation sequence**

|Phase|Main objective|Expected result|
|---|---|---|
|A|Repository and process verification|Developers understand existing implementation|
|B|Role and permission verification|Users only see and perform authorized operations|
|C|Shared UI foundations|Consistent navigation, tables, forms and details|
|D|My Work and project context|Clear work ownership and project navigation|
|E|Construction workflows|Connected tasks, RFIs, issues and documents|
|F|HR and Finance workflows|Reliable workforce and financial checkpoints|
|G|Reporting and AI|Traceable decision support|
|H|Adoption and testing|Employees can perform their actual jobs|
|I|Controlled rollout|Verified implementation using real ORRA processes|

### **Do not redesign every screen simultaneously**

This is important for the ongoing UI refactoring.

A complete visual overhaul can create unnecessary regression risk.

Instead:

1. Establish shared components and design conventions.
    
2. Select one high-value workflow.
    
3. Improve its complete user journey.
    
4. Validate its behavior with actual roles.
    
5. Apply the pattern to similar modules.
    
6. Remove duplicated or inconsistent implementations only after verifying usage.
    
7. Repeat.
    

The result should be a coherent application rather than a series of independently redesigned screens.

## **Recommended UI/UX acceptance criteria**

A page should not be considered complete merely because it looks visually polished.

Use these criteria for every redesigned workflow.

|Category|Acceptance criteria|
|---|---|
|Usability|The intended user can identify the purpose of the page|
|Navigation|The user can locate the next action without searching unrelated modules|
|Ownership|Responsible person is clearly visible|
|Status|Current state and next expected action are understandable|
|Permissions|Unauthorized actions are unavailable and rejected by the backend|
|Data|Existing records and relationships are preserved|
|Feedback|Submission and error states are clear|
|Accessibility|Keyboard, contrast, labels and responsive behavior are supported|
|Mobile|Important field operations work on small screens|
|Audit|Consequential changes retain appropriate history|
|Performance|Large tables and lists remain usable|
|Consistency|Common interactions behave similarly across modules|

### **User testing scenarios**

Developers should test actual work scenarios rather than simply asking users whether they like the design.

|Test user|Scenario|Expected outcome|
|---|---|---|
|Senior Architect|Find a drawing and review its latest revision|Finds the correct issued revision|
|PM|Identify overdue work across two projects|Finds the responsible person and next action|
|Engineer|Report an issue and assign corrective work|Creates a traceable issue and task relationship|
|Site Personnel|Submit a photo of a construction problem|Successfully submits evidence with project context|
|HR|Identify attendance exceptions before payroll preparation|Finds incomplete records|
|Finance|Return an incomplete purchase request|Provides a reason and sends it to the correct user|
|Consultant|Review an assigned RFI|Can access only authorized project information|
|Admin|Register a newly awarded project|Creates complete administrative records|
|IT Designer|Deactivate a departing employee|Prevents new access while retaining historical records|
|Owner|Identify a project with significant risk|Finds supporting information and accountable PM|

**Suggested adoption measurement:**

- Time required to complete common tasks.
    
- Number of incorrect submissions.
    
- Number of records returned for missing information.
    
- Percentage of users who complete operations without assistance.
    
- Overdue workflow actions.
    
- Failed uploads and incomplete submissions.
    
- User satisfaction and reported difficulties.
    

Do not judge adoption by login frequency alone.

# **THE DEVELOPER AND AI SOURCE-OF-TRUTH STANDARD**

## **How developers and AI agents must interpret this documentation**

This is one of the most important parts of the entire consolidation.

The documentation should not become another source of conflicting requirements.

An AI coding agent must be able to distinguish:

1. What the business actually requires.
    
2. What ORRA has confirmed.
    
3. What the wiki recommends.
    
4. What has already been implemented.
    
5. What is still incomplete.
    
6. What is awaiting business approval.
    
7. What should not be implemented yet.
    

### **Requirement classification**

Every requirement should be assigned one of these classifications.

|Classification|Meaning|Developer instruction|
|---|---|---|
|Confirmed|Explicitly established business decision|Implement according to approved requirements|
|Verified implementation|Confirmed in the current repository|Preserve unless an authorized change is required|
|Recommended|Proposed improvement based on industry practice|Evaluate before implementation|
|Pending confirmation|Requires ORRA's decision|Do not hard-code as an approved business rule|
|Blocked|Depends on an unresolved decision or integration|Do not implement the blocked capability|
|Historical|Previously documented but potentially superseded|Use for context, not automatic implementation|
|Deprecated|Explicitly replaced by a newer decision|Do not reintroduce|
|Not applicable|Does not apply to the relevant project or workflow|Do not force the requirement|

**Critical instruction:** A recommendation in this consolidated blueprint does not automatically become an approved business requirement.

For example, recommending a more flexible project closeout process does not authorize an AI agent to remove existing mandatory lifecycle checks without reviewing the relevant decisions and implementation.

## **Documentation authority and precedence**

The wiki contains materials from different periods. An older document may describe a process that has subsequently changed.

Therefore, developers and AI agents should follow this precedence:

**1. Explicitly confirmed current business decisions**

Latest client-approved decisions and documented reconciliations.

**2. Current repository implementation**

Existing backend rules, frontend behavior, database schema, authorization and tests.

**3. Current consolidated business process documentation**

Approved workflows, role responsibilities, forms and process relationships.

**4. Historical wiki documentation**

Earlier requirements, interview notes, design proposals and assumptions.

**5. Industry references and design recommendations**

Procore, Autodesk, monday.com and other reference products.

This is an interpretation and verification hierarchy, not permission to silently change existing business behavior.

When a confirmed business decision conflicts with current code, document the discrepancy and propose a controlled change.

When the business decision is unclear, raise the question instead of guessing.

## **Mandatory rules for AI coding agents**

The following should be treated as permanent working instructions.

### **Before starting any development task**

1. Read the repository's root `CLAUDE.md`.
    
2. Read the relevant WP7 documentation referenced by it.
    
3. Read `refactor-notes/wp7-progress.md`.
    
4. Read `refactor-notes/wp7-design-decisions.md`.
    
5. Inspect the current implementation of the affected feature.
    
6. Inspect the relevant backend endpoints, database models, permissions and tests.
    
7. Identify whether the requested change is already implemented.
    
8. Identify whether the requirement is confirmed or still pending.
    
9. Present a plan for changes that could affect business behavior or multiple modules.
    

The root `CLAUDE.md` remains the permanent project instruction source. Do not unnecessarily duplicate or overwrite its instructions.

### **During implementation**

AI agents must:

- Reuse existing business entities.
    
- Reuse established workflow logic.
    
- Avoid creating duplicate data models.
    
- Preserve current authorization.
    
- Avoid hard-coded mock data in production workflows.
    
- Maintain existing record relationships.
    
- Preserve audit history.
    
- Use existing design-system components.
    
- Follow the established frontend architecture.
    
- Avoid introducing unnecessary dependencies.
    
- Avoid changing unrelated modules.
    
- Preserve responsive behavior.
    
- Avoid changing business rules through UI-only changes.
    

### **After implementation**

The agent must:

1. Run the applicable tests.
    
2. Run type checking.
    
3. Run linting where applicable.
    
4. Run the production build.
    
5. Inspect the actual modified screens.
    
6. Verify the relevant role permissions.
    
7. Test the workflow from beginning to end.
    
8. Check for regressions in related modules.
    
9. Update the progress documentation.
    
10. Report exactly what changed and what remains incomplete.

# **A PRACTICAL END-TO-END EXAMPLE**

## **How all the roles work together in one real construction scenario**

The following example demonstrates why the system needs connected workflows instead of isolated modules.

![[Pasted image 20261203234052.png]]

**Scenario: A foundation construction discrepancy is identified.**

A Site Personnel employee notices that the reinforcement arrangement does not match the latest drawing.

### **The complete process**

1. **Site Personnel — Reports the issue**
    
    Takes photographs, identifies the location and describes the discrepancy.
    
    Issue created
    
2. **Engineer — Assesses the issue**
    
    Opens the issue, reviews the photographs and checks the current drawing revision.
    
    Technical assessment
    
3. **Engineer — Requests clarification**
    
    Determines that an RFI is required and submits it with the supporting drawing reference.
    
    RFI submitted
    
4. **PM — Coordinates the review**
    
    Ensures the correct professional receives the RFI and monitors its due date.
    
    Coordination
    
5. **Architect / Consultant — Responds**
    
    Reviews the technical question and submits the applicable clarification.
    
    Response received
    
6. **Engineer — Determines corrective action**
    
    Reviews the response and establishes the technical requirements for correction.
    
    Action defined
    
7. **PM — Coordinates execution**
    
    Assigns the necessary corrective work and coordinates any schedule implications.
    
    Work assigned
    
8. **Site Personnel — Performs correction**
    
    Completes the work and submits supporting photographs.
    
    Correction submitted
    
9. **Engineer — Verifies correction**
    
    Inspects the result and records whether the correction is acceptable.
    
    Verification
    
10. **PM — Monitors closure**
    
    Confirms the related work and project records are properly updated.
    
    Workflow completed
    

### **What should the application automatically connect?**

|Record|Connection|
|---|---|
|Original issue|Site report and photos|
|Technical assessment|Engineer and issue|
|RFI|Original issue and drawing|
|RFI response|Assigned reviewer and RFI|
|Corrective task|Issue and Engineer's instruction|
|Progress evidence|Corrective task|
|Verification|Original issue and corrective task|
|Project history|All related records and decisions|

### **What should the PM see?**

The PM should not need to manually assemble all these records.

The PM's project dashboard should show:

- Original issue.
    
- Current RFI status.
    
- Current responsible person.
    
- Corrective task.
    
- Latest evidence.
    
- Verification status.
    
- Schedule impact, if established.
    

### **What should management see?**

Management should see the significant project impact, not every technical interaction.

For example:

- One technical issue is affecting foundation work.
    
- The issue has an assigned professional.
    
- A clarification has been received.
    
- Corrective work is awaiting verification.
    
- The PM has an identified next action.
    

This creates a chain of accountability from the construction site to company management.

# **FINAL RECOMMENDATIONS AND DEVELOPMENT DECISIONS**

## **My strongest recommendations for Orra-ERP**

These are the changes I consider most valuable based on the consolidated business model and the usability requirements.

|Rank|Recommendation|Importance|Reason|
|---|---|---|---|
|1|Build around My Work|Critical|Every employee needs to know what to do next|
|2|Establish a consistent Project Overview|Critical|The project must be the central operational context|
|3|Show Ball in Court everywhere|Critical|Prevents confusion over responsibility|
|4|Connect issues, tasks, RFIs and documents|Critical|Preserves actual construction workflow relationships|
|5|Improve document revision management|Critical|Prevents use of incorrect or superseded drawings|
|6|Simplify site mobile operations|Critical|Makes adoption possible for field personnel|
|7|Standardize approval interfaces|High|Makes business decisions understandable and traceable|
|8|Improve forms and contextual instructions|High|Reduces errors and digital literacy barriers|
|9|Introduce actionable notifications|High|Prevents users from missing required actions|
|10|Provide activity timelines|High|Improves accountability and traceability|
|11|Introduce global search|High|Reduces navigation difficulties|
|12|Improve role-specific dashboards|High|Reduces information overload|
|13|Add contextual AI assistance|Medium|Helps employees understand unfamiliar workflows|
|14|Improve offline field support|Medium|Addresses site connectivity challenges|
|15|Expand management analytics|Medium|Improves decision-making once data quality is reliable|

## **Decisions that should not be implemented without confirmation**

These items must remain separate from approved development requirements.

|Decision|Current position|
|---|---|
|Final Google Drive architecture|Blocked|
|Google Drive migration|Blocked|
|Direct Google Drive access policy|Pending|
|Complete payroll rules|Pending|
|Leave Management|Not part of the confirmed current backend scope|
|Final project service transitions|Pending|
|Government project workflow|Pending|
|Final document retention policy|Pending|
|Full DCO role and screen responsibilities|No separate backend DCO role; screen-level responsibility requires verification|
|Consultant post-completion access|Pending|
|Final project closeout requirements|Requires business confirmation|
|Finance responsibilities beyond established scope|Pending|
|Optional lifecycle gates|Requires approval|

Do not mistake a proposed UI improvement for approval to implement a new business process.

# **THE FINAL TARGET PRODUCT**

## **What Orra-ERP should ultimately become**
![[Pasted image 20261203234136.png]]

Orra-ERP should evolve into a unified construction operations management system with five interconnected layers.

**LAYER 1 — USER EXPERIENCE**

Role-based Home · My Work · Mobile · Accessible forms

**LAYER 2 — BUSINESS OPERATIONS**

Projects · Tasks · HR · Finance · Technical Work · Documents

**LAYER 3 — WORKFLOW AND ACCOUNTABILITY**

Approvals · Assignments · Ball in Court · Notifications · Audit

**LAYER 4 — INTELLIGENCE AND DECISION SUPPORT**

Proposal Validation · AI Assistance · Impact Awareness · Reporting

**LAYER 5 — TRUST AND DATA FOUNDATION**

Database · Authorization · Document Security · Data Integrity · Auditability

## **The principles that must guide every future development decision**

1. **Business before software:** Understand the actual construction process before creating or changing a module.
    
2. **People before complexity:** The system must be usable by employees with different levels of digital literacy.
    
3. **Project-centered operations:** Project records should remain connected throughout their lifecycle.
    
4. **Clear accountability:** Every actionable workflow must identify its responsible person.
    
5. **Technical integrity:** Drawings, revisions, approvals, and technical decisions must remain traceable.
    
6. **Separation of duties:** Requesting, reviewing, approving, and executing should follow authorized responsibilities.
    
7. **Progressive complexity:** Beginners should see straightforward actions, while experienced professionals retain access to advanced functionality.
    
8. **Mobile-first field operations:** Site employees should be able to complete essential tasks without navigating complex desktop interfaces.
    
9. **AI as assistance:** AI should support professional judgment rather than replace it.
    
10. **Preserve existing functionality:** UI refactoring must not silently alter business rules or destroy existing relationships.
    
11. **Evidence-based development:** A feature is not complete because an AI agent says it is complete. It must be verified against the actual application and business process.
    
12. **Controlled change:** Unresolved business decisions must be documented and approved before they become permanent system behavior.
    

# **Final assessment**

The most important change in direction I recommend is moving Orra-ERP away from being perceived as a collection of role-specific administrative dashboards and toward being a **connected construction work-management platform**.

The distinction is significant.

A traditional ERP-oriented interface often asks:

- Which module do you want to open?
    
- Which record do you want to edit?
    
- Which form do you want to complete?
    

A construction-oriented interface should instead ask:

- What project are you working on?
    
- What work needs your attention?
    
- What is preventing the project from progressing?
    
- Who needs to act next?
    
- What information supports the decision?
    
- What happens after the action is completed?
    

That shift will make the system substantially more understandable to both experienced construction professionals and employees who are less comfortable with digital applications.

My strongest UI/UX recommendation is to make **My Work, Project Overview, and connected Record Details** the three foundations of the application.

Procore provides the construction-oriented operating model, Autodesk provides the technical-document discipline, and monday.com provides the accessible work-management interaction patterns.

Orra-ERP should bring those strengths together while retaining its own approved company workflows, authorization rules, and business requirements.