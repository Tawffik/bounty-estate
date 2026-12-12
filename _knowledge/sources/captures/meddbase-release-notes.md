fetched 2026-12-07 by the clinical-knowledge lane, public source, no request to a target host.
source: Meddbase Help Center, Maintenance Release Ongoing Release Notes, updated 2025-11-10
url: https://helpdesk.meddbase.com/hc/en-us/articles/360015705357-Maintenance-Release-Ongoing-Release-Notes

[1] Maintenance Release Ongoing Release Notes – Meddbase Help Center — helpdesk.meddbase.com
https://helpdesk.meddbase.com/hc/en-us/articles/360015705357-Maintenance-Release-Ongoing-Release-Notes

Maintenance Release Ongoing Release Notes – Meddbase Help Center

# Maintenance Release Ongoing Release Notes 

 Sam Wood 

- Updated November 10, 2025 13:44

Here you'll find an up to date list of all changes made during Maintenance releases. 

The next maintenance release is scheduled for the 10th of November at 10:30 PM UK time. 

## 10th November Release

- Import Schemas

- Fixed an issue in the import schema definitions where dynamic code values were not wrapped in curly braces, preventing correct interpolation and causing import failures.
- Print Label – Access Denied

- Resolved an access permissions issue that prevented users from reprinting labels via the new Reprint Label feature.
- Work Counters Performance

- Improved Start Page performance by making task counter calculations asynchronous, preventing timeouts caused by synchronous loads under certain conditions.
- Refund User Display

- Fixed an issue where refunds were incorrectly recorded under the original invoicing user instead of the user processing the refund.
- Metafield History Tooltip

- Fixed a display issue where hovering between metafields and regular fields could temporarily prevent field history from appearing.
- Enterprise API – Service Webhooks

- Updated Service webhooks so all service subtypes now fire as “Service,” with a new `Subtype` field to distinguish between appointment types, procedures, and other service types.
- Enterprise API – Insurer and Related Endpoints

- Added missing `contactId` and `memberNo` fields to person insurer, employer, legal, and school endpoints (GET and PUT). Ensured creditor endpoints remain consistent.
- Enterprise API – V1 Checklist Improvements

- General refinements to v1 endpoints, including folder structure updates, flexible filtering, sorting, pagination, improved documentation, and UK English standardisation.
- Portal Address Validation Message

- Updated validation message on the Patient and OH Portals to better align with global address labelling, clarifying which address fields are required when saving profile updates.
- Webhooks – Common Catalogue Entities

- Added webhook events for a broad range of common catalogue entities, including AbsenceReason, AppointmentForm, ClinicalForm, DiagnosisCode, EmployeeType, PathwaysTrigger, and others.
- Rule Set Validation

- Added safeguards to prevent rule sets from referencing themselves during import, addressing a rare configuration error scenario.

## 3rd November Release

- Enterprise API (Beta)

- Renamed Patient webhooks to Person for consistency across the API.
- Added webhook support for all service sub-types, including appointment types, procedures, products, tests, modules, vaccinations, and PACS services.
- Patient Management

- Improved the patient merging process with safeguards to ensure patients retain access to their portal accounts, including helpful warnings when attempting to merge records where one has a portal account.
- Billing Rules

- Added the ability to apply pricing rules based on time of day and day of week, allowing for more flexible pricing models such as different rates for out-of-hours services or weekends
- Patient Appointments System

- Enhanced templating capabilities in medical history documents to allow reference to the patient's complete timeline data, with recursive capabilities for more complex document generation
- Activity Tracking

- Improved the activity feed update mechanism to ensure real-time updates by sending relevant events directly to the browser while the page is open, enhancing reliability under heavy load.
- Pathways

- Resolved an issue with pathway task state priority, ensuring that tasks which fail during auto-skip are appropriately marked as failed rather than remaining in a skipped state.
- Enterprise API

- Fixed an issue where GUIDs could not be used as path parameters for the site resource endpoint, which previously returned an invalid request error.
- Electronic Health Records

- Fixed errors when printing labels where multiple templates were defined or when printing from forms with form data.
- Fixed an issue where starting a pathway document review via consultation was not displaying the clinical form as expected
- Appointments

- Fixed a slot finder bug that caused payer details to change incorrectly for site-specific modules.
- Resolved an intermittent issue where the calendar could fail to display in the clinician diary.

## 27th October Release

- Optimised security/rights queries across Start Page (Work, Delegated Work) and Search → Contacts to improve load times.
- Reduced security query cost by removing CERTIFICATE joins (type data cached in PROFILE_CERTIFICATE_CACHE); enabled automatically after DB migration.
- OH Portal: Added configurable cross-department employee search using Name + Surname + (DOB or Employee Number); gated behind Occupational Health config (requires granular demographics).
- Enterprise API: Moved Create Patient endpoint out of preview; clarified cancellation info in docs; made paging/sorting optional on search endpoints.
- Data Warehouse: Added curated view for Default Charge Bands to simplify analytics.
- Global Address localisation: Updated address labels on Main App payment pages (Invoice, Advance Payments, ZVA) to reflect selected country.
- Metafield charts: New optional mode to show only the last value per appointment; excludes values recorded outside appointments.
- Pathology: Added “Print Label” button on Pathology work items and within Consultations to support late sample handling.
- Xero integration: Adjusted prepayment allocation posting so reversals and invoice payments use the allocation date, improving cross-year reconciliation.
- Patient merge: Fixed an issue where credits did not transfer when merging patients.
- Address presentation: Normalised address layout across all entity types (MP/NMP moved to an Address section; removed redundant line labels, aligned with Patient/Company format).
- System Activity: Added lookup filters (e.g., user/patient/document) to System Activity browser for broader, cross-chamber searches; deprecated legacy event log site.
- HCFA form: Diagnosis codes now populate section 21; associated items map to codes in section 24E using index references.
- Contracts: Deleted appointment types now show as “[Deleted] …” in the “Appointments included” list instead of defaulting to “Total of all appointment types.”
- OH Portal silent match: Added controls to disable employee creation, simplified required demographics for match, and limited demographics displayed after a silent match; improved error messaging to avoid unnecessary information disclosure.

## 20th October Release

- Improved the Pathology Results worklist Summary to include more information - including Request Date in the summary text
- Improved the Pathology worklist dialogue title by adding Patient name
- Added Name and Code to the Person Status Search enterprise API endpoint
- Fixed an issue which could cause the API gateway to throw an exception due to a lack of a binding redirect
- Improved the performance of the security/rights query which runs as part of any report server report
- Closed an edge case which could cause the enterprise API to error if a booking request was made with a start date before 01/01/1753
- Added new webhooks for Invoice related actions to the enterprise API
- Changed the path and improved filters for patient/person related enterprise API endpoints

## 13th October Release

- Fixed an issue which could cause some documents not to open using the MS WebDav plugin.
- Fixed an issue which could prevent Patient.Update webhooks from triggering.
- Improved the implementation of the PERSON_DEFAULT_CHARGEBAND field in the data warehouse
- Added additional rights checks to enterprise API endpoints
- Improved how credits are applied when dates overlap for credits provided via different charge bands
- Fixed an issue which removed the margins from documents created when a Patient answered a questionnaire
- Improved the implementation of clinical form binding functions working with numbers in Patient Data Fields to remove some erroneous errors
- Updated the Person e-API endpoints with new path structure
- Added an option to include a 'Go to Consultation' button on Pathology work items
- Added an option for force the slot finder to use the same clinician for multi part appointments, if service configuration calls for the same role/specialism more than once
- Improved documentation of the enteprise API OAuth endpoints
- Added the ability to display non-UK address formats on the Patient Portal
- Fixed an issue which could cause a delay in Contact Log events being added to the log view
- Improved the validation of the Charge Band sign up code to prevent duplicate sign up codes from being configured by mistake
- Improved validation of the import of Nominal and Department codes import layer to match in app configuration limits
- Fixed an issue which prevented a charge band from being deleted when a Wiped Patient had been associated with it

## 29th September Release

- Fixed an issue which could cause slots not to be returned if Minimum Interval Credit rules contained only 'Test' Services
- Added additional data to the Questionnaire request table in the Data Warehouse
- Improved validation so that erroneous appointment status changes are no longer possible; 

- Arrived appointments can't be DNA'd or cancelled
- Discharged appointments can't be DNA'd or cancelled
- DNA'd or cancelled appointments cannot have their status changed
- Made many additions to the Enterprise API; 

- Deprecated booking/public-charge-bands, replaces with resource/change-band/search
- appointment/{id}/external-id -> resource/appointment/{id}/external-id
- appointment/external-id -> resource/appointment/search-external-id
- Implemented Appointment Being Seen action
- Implementaed Appointment Arrived action
- Improved Charge Band endpoints and documentation
- Improved validation of Patient Data Field data entry
- Resolved an issue which caused an error message to be presented when updating the Password Policy section of Security Policy configuration
- Added an action to the Enterprise API to remove a Split Medical Record context decision

## 22nd September Release

- Fixed an issue which caused Services to be ordered incorrectly in the Eligibility & Cases view
- Improved the view of current bookings in the Eligibility & Cases view
- Fixed an issue which could cause multiple versions of a clinical form to be created against an appointment when the Clinical Form was updated before the appointment was arrived
- Fixed an issue where department names including an apostrophe would be displayed incorrectly on the OH Portal
- Fixed an issue where saving a new Employee Status could cause an error
- Removed the 'Layout' button from the Appointment Admin screen.

## 15th September Release

- Resolved an issue which could cause invoices to be incorrectly credit noted in Xero when sent before an appointment.
- Resolved an issue which caused imported patients to appear as if they had been merged when they had not.
- Improved Pathway performance by reducing the number of database queries run during execution.
- Resolved an issue which prevented documents from printing when the file name contained a forward slash.
- Improved Enterprise API gender search filters to ensure consistent results.
- Improved Enterprise API appointment type data, including status handling and clinical form identifiers.
- Removed the legacy Pathway counter system, keeping the new counter system in place.
- Added the ability for clients to capture driver’s licence details in patient demographics.
- Resolved an issue which prevented new card payments from displaying on invoices immediately.
- Resolved an issue which allowed JQuery functions in clinical form functions to bypass validation.
- Resolved an issue which created duplicate Sites when repeatedly clicking ‘Save’ in Site Management.

## 8th September Release

### Service Credits and Billing

- Service credit start date for individual services - Added a new Service Credit Rule setting for 'Unique Start Date per patient based on service provision'. This allows a patient's credit allocation to depend on the last time a credit was consumed, with renewal dates based on booking dates.
- Hide Bill for individual services behind TB feature flag - (Feature Flagged) Added new feature flags to control "Bill for individual services" and "Bill for module as procedure" options in the Services configuration.
- Contract Management Phase 5 - Eligibility & Cases - show non-default chargebands - Enhanced the E&C section to show all chargebands (non-deleted, version 3) where there are credit rules with available credits, not just default chargebands.
- Contract Management import tool validation update - Removed the validation for renewal date that restricted it from being after the "End Date" of the contract in the import tool, matching the change previously made in the Meddbase UI.

### Enterprise API (Beta)

The Enterprise API is currently in beta and available to a limited number of customers. 

- Enterprise API v1: Added 'Preview' tag to endpoints that aren't ready for v1 and moved the appointment cancellation info endpoint to a more RESTful path structure.
- Enterprise API v1 checklist: Clinicians - Refactored Clinician endpoints with path changes, improved return types, and new search functionality with flexible filters.
- Redoc endpoint - Added a Redoc GUI for the Enterprise API specification
- Appointment Type - Flexible Filters - Refactored the appointment-type endpoint to resource/service/search-appointment-type POST with flexible filters including service ID and legacy appointment type ID.
- Appointment Type ID - Deprecate - Changed appointment-type/ to resource/service//appointment-type with additional data.
- Appointment - Flexible Filters - Refactored the appointment endpoint to resource/appointment/search with POST method and flexible filters.
- Clinican Form - Search by Name - Changed clinical-form/search-by-name to resource/clinical-form/search with flexible filters.
- Clinical Form - Submit Answer - Changed clinical-form/submit-answers to action/appointment//submit-clinical-form-answers.
- Cost - Deprecate - Deprecated the appointment/cost endpoint as it was unhelpful in its current form.
- Appointment ID Cost - Deprecate - Deprecated the appointment//cost endpoint as it was unhelpful in its current form.
- Appointment - Linked Documents - Changed the endpoint to resource/appointment//linked-document, removing paging and filters.
- Linked Document - Changed document/linked-document to resource/document/search[1]linked-appointment.
- Search Document - Changed document endpoint to resource/document/search POST with flexible filters.

### Patient and Address Management

- Global Address Localisation & Validation - Main App Label Changes - (Feature Flagged) Added country-specific address field labels throughout the application, configurable via app settings or Testbed override.
- Multi part appointment attendees import support - Added import support for appointment attendees with different durations and start times than the appointment itself.
- Improve 'Adobe Tab title' for downloaded SAR documents - (Feature Flagged) Changed the Adobe tab title for downloaded Subject Access Request documents to "Medical Record ()".

### Electronic Health Records

- Calculated fields update on bound field changes - Enhanced calculated fields to update automatically when a source field changes via binding, ensuring consistency with direct edits.
- Calculated fields update on undo - (Feature Flagged) Added functionality for calculated fields to automatically recompute when a user undoes a change on a source metafield.
- Set up webhook for requests for new pathology - Created a webhook event trigger for when a Request is created or updated.
- CDS Prescribing link to SNOMED Review screen - Added a warning message and link to the SNOMED Review screen when CDS prescribing warnings include System Suggested SNOMED codes.

### Platform

- Update login page background for autumn - Updated the login page background to an autumn design.
- Kill legacy pathways query systems - Removed deprecated pathways query systems.
- Minor index updates on MESSAGE - Optimised database performance by dropping inefficient index IX_MESSAGE_2 and adding additional columns to IX_MESSAGE.
- ExternalAuth service does not have the System.Data.SqlClient package - Added the System.Data.SqlClient package reference to the ExternalAuth service project to fix health check endpoint errors.
- Payments General security improvements for Opayo PI - (Feature Flagged) Enhanced security for Opayo PI payment flows by reducing data passed through query strings, encrypting client secret values, and improving data handling.

### Bug Fixes

#### Document Management

- DocMan downloads an incorrect empty HTML during outages - Fixed an issue where Document Manager would download an empty HTML page without informing the user when there was a problem accessing a document from DFS. The server now returns HTTP 500 status code and properly displays an error.

#### Service Credits

- GSC not recalculating - Fixed an issue where Group Service Credits were not automatically updating in the Eligibility & Cases section after booking appointments.
- Duplicates in eligibility when both payer and other payer are the same - Resolved an issue where duplicate entries appeared in Eligibility when the same payer was set as both Payer and Other account, causing the correct credit information to be stuck in Loading.

#### Electronic Health Records

- Patient data fields: Recalculate button does not work if the recalculated value is the same - Fixed an issue where the Recalculate button for patient data fields would update the recorded time in the UI but not in the database if the recalculated value was the same as the previous value.

#### Patient Management

- Unable to save a patient with Unavailable chargeband - Fixed an issue where it was not possible to save a patient with the Unavailable chargeband due to a parameter order mismatch. Also improved exception logging to capture both first and last exceptions.

#### Integrations

- Wiping process not running Could not load file or assembly 'MathNet.Numerics' error - Fixed an issue where the wiping process was failing due to a missing assembly reference to MathNet.Numerics.

#### Portals

- Notifications don't hide after clicking on 'All notifications' - Fixed an issue in the Referral Portal where the notifications menu would not automatically hide after clicking on "All Notifications".

#### Pathways

- Pathway report not being filtered by date parameters - Fixed an issue where pathways reports were not being correctly filtered by date parameters, showing results outside the specified range.

## 1st September Release

1. Resolved an issue that could prevent additional services from being added to the booking when a Site Session has a billing tag added. 'Add/modify services' will now correctly return a list of valid appointment services
2. Improved the Enterprise API endpoints for Departments and Divisions with better validation and return wrappers
3. Added the ability to 'undo' an addition to a Patient Data Field
4. Improved the Membership payment workflow to more reliably refund a temporary payment quickly instead of waiting for a background job to clean it up, as well as associating payments with memberships more quickly
5. Improved the Patient Eligibility Contract rules so that if a patient meets an age criteria in the future, slots will be returned from that date onwards
6. Cleaned up the Audit Logging of a patient registering via the Patient Portal API to no longer create 2 address entries
7. Added a new Enterprise API endpoint for amended an Appointment's booked services

## 26th August Release

1. Resolved an issue which caused a Silent Match on the OH Portal to fail when creating a User account for which a Patient Record already exists.
2. Improved indexing on the Profile Certificate cache to improve performance
3. Added Enterprise API endpoints for; 

- Confirming a Reservation
- Cancelling a Reservation
- Providing Cancellation information
- Appointment booking questions
- Retrieving Appointment ID
- Searching Timeslots
- Retrieving Reservations
- Retrieving Cancellation Rules
- Improved Gender endpoint
- Improved Diagnosis Code endpoint
- Improved Error Codes
4. Added a Pathway Trigger for Patient Creation
5. Improved logging for; 

- When a Site is changed against a Billing Item
- When invoice data is changed

## 18th August Release

1. Improved the reliability of automated testing
2. Improved the presentation of dates in the Medical History, dates will now appear in full, instead of the last digit overflowing and disappearing from view
3. Improved the view of System Activity, to show all Date Times for recent activity, instead of simply showing 'today'
4. Added instructional text to the SNOMED Codes review screen, informing clinicians as to the intended use of the page, as well as help text when the Split Medical Record feature is enabled to make it clear that some codes may not be displayed if they were recorded under a different Medical Policy

## 11th August Release

1. Updated the Enterprise API Endpoints for Appointment Types
2. Ensured that Pre Appointment Questionnaire documents are correctly associated with the appointment which they were created for, for reporting purposes and for the Enterprise API
3. Added Import Layer support for Company Administrative Reminders

## 4th August Release

1. Improved the validation of data entered using Opayo PI payment windows, special characters will be escaped properly so as not to be sent HTML encoded
2. Fixed a broken icon in Admin > Config > Online portal, and removed a pesky floating 'x' present on some worklist screens such as billing items
3. Fixed an issue which could cause telemedicine calls to fail to connect if the user is using the Firefox browser
4. Made minor improvements to the data quality logic used to populate the Data Warehouse
5. Improved the permissions checked for Linked Document Enterprise API endpoint
6. Added Enterprise API endpoints for; 

- Departments
- Divisions
- Sites
7. Added support for Date Localisation in the main application
8. Added an optional flag for prompting users if they are sure they want to share a document with a patient
9. Fixed the ability to add 'data' column to reports when working with the Lab Results root table
10. Prevented Questionnaires from being sent to patients without a mobile number, if a 2FA SMS is required to access them

## 28th July Release

1. Resolved an issue which could present an unhelpful error when cancelling a payment using Opayo PI
2. Fixed an issue which allowed appointments booked via the Enterprise API to have a finish time before their start time
3. Added a new Procedure Code Field to all Service Types, and ensured that Procedure Code prepopulates correctly on to Billing Items generated from those services
4. Added 'Gold layer' tables to the Data Warehouse for Questionnaire questions and responses
5. Added new Enterprise API endpoints covering documents linked to appointments
6. Fixed a typo in default start page layouts; changed 'Licences' to 'Licenses'

## 21st July Release

1. Added a configuration setting in Admin > Config > Accountancy for 'enable legacy balance highlight' - enabling this setting will cause any outstanding balance on an invoice to display in red
2. Added a configuration setting in Admin > Config > Booking for 'enable multi-site cache appointments - enabling this setting will put an additional check in Slot Finder and API bookings that detects whether a clinician has an existing booking at another site, and prevents those bookings
3. Fixed a type on the Credit Note problem dialogue
4. Fixed an issue with pagination on the 'Employee overview' section of the OH portal, which was causing issues when multiple pages of data existed for a type of data, e.g. referrals. Pagination and page controls now work correctly
5. Resolved an issue with booking using specific Authorisation codes which were linked to object store items
6. Added 'custom form' Opayo PI support to the Patient Portal API, allowing customers to utilise payment forms with a better user experience than the stop Opayo PI form
7. Fixed an issue which caused invoices to be generated erroneously on cancelled appointments, if an authorisation was added to them. Cancelled appointments will no longer generate invoices in this instance
8. Added Webhooks for; 

- Medical Persons
- Departments
- Sites & Locations
- Appointment Types
9. Fixed an issue which caused merged patient contact logs to show the incorrect time of contact and responsible user. Merged records will now show the correct time and user against each contact
10. Resolved an issue which caused the 'Document being edited by' message on documents to show the wrong user

## 14th July Release

1. Fixed an issue which prevented the User's Full Name being populated after adding an account whencreating a new user.
2. Fixed an issue which prevented filters being applied to Appointment Type and Status on the Pathology worklist.
3. Improved the security of the edit user process. Users now require the 'Can modify role, or 'Can modify company security policy' permissions in order to change a user's email address. Additionally, changes to user email address will require a Save before a password reset action can be taken.
4. Improved the user experience on the edit user dialogue; clicking Cancel will no longer validate fields that were edited before choosing to Cancel and discard the changes.
5. Improved the behaviour of Editable Binding on checkbox fields to bring them in to line with the behaviour of other field types
6. Improved the validation of the Secure Document Share Service settings - it is no longer possible to set an expiry date of 0 days or lower.
7. Fixed an issue which was causing Medical Person Suffix to appear twice in search results
8. Improved the UI of the booking confirmation screen when an attendee has a long name. The name will now correctly overflow to preserve the ability to select or de-select the attendee.
9. Improved the user experience of the User Management process. If an account is selected which is already assigned to another user, the error dialogue will inform which user account it is assigned to.

## 7th July Release

1. Fixed an issue which caused the (i) button not to show information on the Report builder aggregate field
2. Fixed an issue which caused the Patient Eligibility 'Age to' setting to act inclusively instead of exclusively
3. Allowed the 'Refund match' setting to be enabled for all clients. The new setting appears in Admin > Config > Accountancy
4. Fixed an issue which prevented questionnaire answers from being mapped to Clinical Forms if the patient's answer contained an apostrophe
5. Replaced the old [advice] label with an (i) icon on Healthcode settings fields on Company Details
6. Replaced the login screen logo
7. Added import layer support for Contract Management fields and Patient Contract Assignments
8. Added the 'Enable sharing OH Portal document links by email' for all clients. Located in Admin > Config > Online Portal, this setting allows links to be sent to OH portal users which direct them to a document shared with the Employer
9. Changed the way recurring payments are processed to be repeated from the last succesful transaction. This should decrease the change of recurring payments failing
10. Added the ability to remove Opayo tokens by removing the payment method/card from the Patient's record
11. Added a new Document Post endpoint to the Enterprise API

## 30th June Release

1. Added support for Opayo PI integration in addition to the current Opayo Server integration
2. Added support for assigning Charge bands to Contracts to improve the accuracy of bookings made for said contracts
3. Updated the index on the Email table to improve performance
4. Made various improvements and additions to the Data Warehouse; 

- Added Site to Billing Items root table, and rebulked historic data for this
- Added Pathology Order Request tables
5. Added Requesting Profile to the Order Request table in the Meddbase Report Server
6. Made various improvements and additions to the Enterprise API; 

- Improved the validation and responses of the Appointment endpoint
- Improved the validation of the Save Card Details endpoint
- Added more verbose and descriptive error codes to various endpoints
7. Resolved an issue which caused charts that should be hidden by Clinical Form configuration to display on the Medical History screen
8. Improved the configuration options for Chart axes to make axis labels easier to read
9. Enabled the 'Administrative Reminders' configuration option for all clients
10. Improved the Pathway Trigger configuration screen to correctly display when a deleted Appointment Type was being used for a Pathway Trigger
11. Fixed a typo in the BCC message of the automated email section in email configuration
12. Optimised security certificate queries to improve performance 

## 23rd June Release

1. Resolved an issue which prevented 'Charge by the hour' appointments from setting their price correctly when booked using the Side by Side Scheduler.
2. Improved the Modify Appointments Webhook so that meetings no longer create a Webhook event
3. Improved the wording of the Report Delivery message for Occupational Health referrals.
4. Fixed the ordering of Activity log messages so that they are once again ordered alphabetically
5. Resolved an issue which could prevent services from picking the correct Charge Band when adding a new payer via Slot Finder bookings
6. Improved the user experience when filling in Questionnaires via the OH and Patient Portal. Saving a questionnaire for later will no longer cause the date format to change when a patient or manager opens a questionnaire which they had previously saved.
7. Fixed a minor UI bug on the Patient and OH portal which could cause hidden elements to show when viewing on a mobile device
8. Refreshed the icons on the User Management page.

## 16th June Release

1. Reworked the Booking Confirmation screen to show more information, more clearly, and updated several icons on the page.
2. Added new webhooks to the Enterprise API for; 

- Get Document by ID
3. Improved the timeslot booking Enterprise API service to correctly set the Chargeband based on the payer
4. Improved the Template Codes used for Invoice Templates, specifically {BillingItems}, so that billing items are now sorted by date
5. Resolved an issue on the Patient Portal which prevented Patients from using the Enter key to complete registration
6. Resolved an issue of the Patient Portal which could prevent patients from registering if they entered a Membership number, and then removed it

## 9th June Release

1. Added a new configuration option to make the Patient Data Fields 'decimal places' field editable, even if the field has data recorded against it. Changing the decimal places setting will cause rounding of recorded data, a full description is available in the configuration menu
2. Improved performance when loading departments in the main application and the Occupational Health portal
3. Fixed an issue that cause the Abnormal Results icon in the Pathology results worklist not to display correctly
4. Fixed an issue that could cause old Appointment Types to cause an error when filtering by them on the Pathology Results worklist
5. Fixed an issue that caused appointment types not to be ordered alphabetically via the Patient Portal API
6. Reworked the Booking Attendees page bottom panel to display more information, more clearly
7. Added new tables to the Data Warehouse; 

- Company Account Open Invoice
- Person Credit Used
- Practice
- Patient Contact
- and refactored some existing tables
8. Enabled Meeting Recurrence for all clients
9. Added new Enterprise API endpoint for Departments
10. Fixed an issue which caused extra pages to display on the OH portal, when there is no data to load on them

## 2nd June Release

1. Patient Data Fields will now correctly obey the number of decimal points set against the configuration of each field. Validation occurs correctly to ensure data is recorded with the correct number of decimal places
2. Resolved a minor issue where part of the Billing Rules tree is displayed erroneously when adding rules to a company
3. Added new Enterprise API endpoints for; 

- Searching for Clinical Forms
- Submitting Clinical Form Data
4. Added additional protections to the Pathways system to prevent Pathway 'cycles' from degrading performance
5. Resolved an issue which prevented Drug History data added through the Medical Log from being deleted
6. Enabled the ability to email an Appointment Confirmation letter for all clients
7. Added the ability to configure the Y axis for Line and Bar charts to always display a minimum range, to allow for better display of background styling sections

## 27th May Release

1. Added new options for Prescribing Search style; clients can now configure; 

- Whether unlicensed drugs should appear in medication searches
- What the drug search style should be (chosen from contains, starts with, or exact match)
2. New Prescribing Configuration section to hold these new settings, and moved some other settings for SignatureRX and similar to this new section in Admin > Config
3. Added new Enterprise API endpoints for filtering document searches on Document ID
4. Added new tables to the Data Warehouse, covering areas such as Company Specialisms, Department Managers, and Authorisations
5. Upgraded the backend technology of the Document Share Service to future proof the system
6. Enabled the new 'Attendee Replacement' behaviour for all clients
7. Resolved an issue which could allow patients to skip the first questionnaire in a Module, if the request was sent by the Pathways system
8. Resolved an issue which caused Single Sign On to be enabled by default for all Employer Companies when the feature was enabled.

## 19th May Release

1. Resolved an issue which prevented new Appointment Types from being created with Tracking Categories.
2. Resolved an issue which prevent Payment Reciept documents being created when 'Paginated Browser Printing' is used.
3. Improved the performance of the booking system when calculating double booking alerts.
4. Improved Postcode Search performance across the application
5. Resolved an issue which would cause chart data not to be displayed if values only exist on a single day
6. Added Enterprise API endpoints for External ID's
7. Added new functionality for Charts on Clinical Forms and Document Templates; 

- Added the ability to style areas of the Chart Background to indicate healthy ranges and similar
- Added the ability to define Axis Date Resolution to charts, to control how frequently chart axis labels are shown
8. Added new Patient Portal API endpoints for Appointment Reservations

## 12th May Release

1. Prescribing

- FirstDataBank Drug Database Update: Updated the FirstDataBank Drug Database to the latest version to support prescribing functionality.
2. Labs

- Pathology Review Notes Template: Improved the {ReviewNotes} template code to display correctly within documents generated from appointments.
- Lab Results with Special Characters: Resolved an issue where lab results containing special characters (e.g., apostrophes in patient names) were not being received correctly when using strict validation.
3. Invoices & Payments

- Performance Improvements to Payment API: Improved performance of the create-payment API call, when used anonymously and with a large volume of invoices.
- Credit Note Creation Correction: Fixed an issue where credit notes raised from Patient Accounts with Strict Invoice Validation enabled were created with incorrect (inversed) values.
4. Charts

- Duplicate Chart Data Handling: Fixed an issue where multiple instances of chart data were displayed if the same patient data field was entered multiple times within the allowed correction period.
5. Scheduling

- Clinician Schedule Visibility: Fix Corrected an issue where newly created users would see all clinicians listed in Clinician Schedules, even when no clinicians were selected by default.
6. Contracts

- Contract Booking Error Fix: Fixed an issue where users encountered an error when adding services to a contract booking, preventing them from proceeding.
7. Date Warehouse (Beta)

- Data warehouse next batch of tables: Added a new batch of tables to the Data Warehouse, providing expanded reporting capabilities. New data includes appointment services, contract booking limits, portal profiles, session templates, and stock management, supporting broader business and operational insights.
8. Enterprise API Enhancements

- Flexible Filters: Enhanced the Enterprise API with flexible filtering options, allowing more advanced and efficient queries. Callers can now use a range of string matching operations such as "starts with," "contains," and "equals" to refine data retrieval.

## 6th May Release

1. Resolved an issue which could cause a clinician's diary UI not to update dynamically
2. Added additional filter to the Linked Documents Enterprise API endpoint
3. Added a new 'Appointment Type' column to the Pathology Results worklist
4. Resolved an issue where cancelling an appointment was not updating a cache correctly if a clinician had two sessions at different sites concurrently
5. Resolved an issue where charts would not appear when sending a document via email
6. Resolved an issue where charts would not generate correctly if generated from a Clinical Form action button
7. Improved the Medical Person search dialogue to be able to disaply 'next 20 results'
8. Resolved an issue where Gauge charts could not be repositioned in Document Templates
9. Added new configuration settings to improve the performance of search on paginated data tables, e.g. 'Find Patient'

## 28th April Release

1. Improved the handling of Webhook events via the Enterprise API
2. Removed the ability to share a Deleted document with a Patient or their Employer
3. Added new Enterprise API endpoints for; 

- Querying Cancellation/DNA/Rescheduling fees
- Marking appointments as Discharged
- Marking appointments as DNA

## 22nd April Release

1. Improved indexing of Pathways Database to improve search and filtering performance
2. Fixed an issue with the Anonymous Appoint Search API endpoints, billing rules with date range applicability will now correctly return slots
3. Improved the Field History view; Field History will be visible within the Consultation screen for non-global fields, as well as global fields.

## 14th April Release

1. Improved the description of the External ID Types import scheme
2. Fixed an issue that could allow merged patient records to be set to Active status through the import layer.
3. Added new filter options to the Documents Enterprise API endpoint, allowing results to be filtered by the 'Shared with Patient' flag
4. Added new Enterprise API endpoints for; 

- Getting company id based on name
- Getting chargeband id based on company and chargeband name
- Getting appointment type id based on name
- Adding clinician
5. Resolved an issue that allowed companies to be linked as both a Parent and Child company simultaneously

## 7th April Release

1. Added an optional warning when creating sessions, to alert to a conflict if the clinician is already scheduled at another Site/Location
2. Fixed an issue when using the new Modify Attendees action, to prevent schedule ordering being lost if the replaced attendee is scheduled for more that 1 'part' of the appointment
3. Fixed an issue which could cause appointment length to be calculated incorrectly after changing an appointment attendee
4. Added new columns to the Query Builder. Service Safe Name and Service Admin Notes are now available under the Services root table
5. Added support to the import layer for Case Creator Profile
6. Fixed an issue which could cause imported invoices to have their number set incorrectly
7. Improved appointment search via the Slot Finder. More available times will now be presented for appointments with multiple attendees due to improvements in the way that valid appointment times are derived during a Slot Search.
8. Fixed an issue which could cause the {Episode.Prescriptions} template code not to produce any results when generated via a Document Template
9. Improved data collection for the Data Warehouse to account for Services owned by other chambers

## 31st March Release

### Appointments and Scheduling

 Add the ability to skip individual conflicting sessions - Improved the schedule overlap conflict dialog to allow users to skip individual sessions rather than using an all-or-nothing approach. This enhancement applies to recurring meetings, session templates, and copying weeks in clinician site schedules.

 Make service eligibility same for unknown sex patient - Fixed inconsistency in service eligibility behaviour for patients with unknown sex, ensuring modules behave consistently across the system.

 Appointment reservations background task - Added a background service that runs every five minutes to delete expired reservations, update caching on diary slots, and remove associated reservation attendees.

### Service Management

 Module length validation - Fixed an issue where module length could be set to a negative number, causing appointments to be shorter than defined.

### EHR and Clinical Forms

Work item status update fix - Fixed an issue where the status dropdown in work item views wasn't correctly updating from 'Requested (awaiting printing)' to 'Requested' after printing.

 HL7 debug tab display fix - Corrected formatting discrepancies between original HL7 messages and their display in the debug tab.

### Integrations

 Meddbase Application Events Refactored - As part of a wider initiative to reconcile web hooks design, several Application Events have been refactored away from using an event handler mechanism, including ActivityViewed, DocumentCreated/Deleted, PatientDocumentCreated/Deleted, PatientMedicalRecordChanged/Viewed, and PatientRecordCreated.

 Finalised authorise-card API - Improved and cleaned up the card authorisation API by removing unnecessary parameters and fixing issues with the JS library implementation to ensure successful completion of card authorisations.

 Allow demographics updates for existing patients via anonymous booking - Added support for updating existing patient demographics when booking anonymously, enhancing the additional fields feature in the new Fast Booking Portal.

### Pathways

 Pathway script HttpPostDocumentPdf fix - Fixed a broken script for posting PDF documents where the code to check PDF extensions was missing a . in the file extension comparison.

### Imports

 Import Description Amendments - Improved import schema descriptions for better user-friendliness across several entities: Appointment, Company, Contact, Existing Appointment, Existing Company Alias, and Existing Company.

### Patient Portal & Fast Booking Portal

 Service not provided error fix on FBP - Fixed an issue in Fast Booking Portal where a "Service not provided" error was being thrown when booking appointments via the Log in option for services never previously provided on any patient CB.

### Bug Fixes

 Deny Rule takes priority over Service Credits fix - Fixed an issue where Deny Rules were incorrectly taking priority over Service Credits even when positioned below them in the Chargeband.

 Chamber Company deletion prevention - Added protection to prevent users from deleting Chamber Companies, which previously could cause the chamber to be unloaded on system restart, preventing user logins.

 Billing Company specification on fee rule imports - Fixed an issue where importing fee rules with a specific billing company was not correctly linking the company in the created rule.

feld_update_detail missing in ChamberExporter2 - Added missing field update details (deletion/restoration events) to the CSV version of Chamber Exporter v2.

## Data Warehouse (BETA)

Note: The following changes apply only to customers with the Data Warehouse add-on enabled.

 Update CDC queries to ensure optimal plans - Updated Change Data Capture queries to force ordering and ensure optimal plans, addressing issues with larger tables.

 Strengthen rowhas to handle poor quality date - Enhanced the rowhash mechanism to better handle low quality data (particularly in addresses) when transforming and loading into the Data Warehouse.

## Enterprise API (BETA)

Note: The following changes apply to the Enterprise API which is currently in beta testing with select customers.

 Confirm reservation endpoint - New endpoint for reservation confirmation with several fixes for reservation handling.

 Ensure double booking check ignores current reservation - Ensures the double booking check takes current reservations into account to avoid reporting false clashes.

 Incorrect slot times returned when Length value is greater than appointment length - Fixing incorrect slot times being returned when the reservation Length is greater than the appointment length.

 Booking limits are not applied to reservations - Adding validation to ensure booking limits are properly applied to reservations.

 Validate attendee accounts and check for time overlaps - Improving validation for attendee accounts and checking for time overlaps in reservations.

 Implement EnableMultiSiteSideBySideCacheAppointments logic - Implementing the same-time blocking logic across multiple sites for reserved appointments.

 Enterprise API endpoint to convert reservation to booking - New endpoint to convert reservations to bookings.

## 24th March Release

1. Added a new Billing Rule for Grouped Service Credits, which allows service credits to be assigned concurrently to multiple services. Consuming 1 of any of the services will use of the Grouped Service Credits.
2. Resolved many edge cases relating to Service Credit usage
3. Added new alerts when creating sessions, copying sessions, creating session templates and assigning session templates which alert the user if any session overlaps with another.
4. Improved the Import Layer schema definitions for; 

- Appointment Types
- Cases
- Case Names
5. Added new Enterprise API endpoints for cancelling Reservations
6. Added new tables to the Data Warehouse; 

- ACCOUNT_SITE_SESSION
- ACCOUNT_SITE_SESSION_APPOINTMENT_TYPE
- ACCOUNT_SITE_SESSION_BOOKING_LIMIT
- ACCOUNT_SITE_SESSION_COMPANY
- ACCOUNT_TRACKING_CATEGORY
- APPOINTMENT_TYPE_SERVICE_MODULE
- APPOINTMENT_TYPE_SPECIALISM
- BILLING_ITEM_TRACKING_CATEGORY
- CONTRACT
- CONTRACT_INVOICE
- CONTRACT_PAYER_TYPE
- CONTRACT_STATUS
- DOCUMENT
- DOCUMENT_EPISODE
- DOCUMENT_TYPE
- MEMBERSHIP_SCHEME
- MEMBERSHIP_SCHEME_INVOICE
- PERSON_CONTRACT
- PERSON_MEMBERSHIP
- SERVICE_CODE
- SERVICE_MODULE_ATTENDEE_DEFINITION
- SERVICE_TRACKING_CATEGORY
- SERVICE_XERO_SERVICE
- SITE_TRACKING_CATEGORY

## 17th March Release

1. Improved descriptions on several import schemas; 

- External ID
- Company
- Custom Fields
- Appointment
2. Fixed an issue that could cause 'Reviewed' state to appear in the Status dropdown for Pathology Requests
3. Improved handling of patient eligibility for anonymous booking workflows. If a patient is found to be ineligible for a service after providing demographic details, more user friendly warnings/errors are shown
4. Improved logging for Service Module configuration

## 10th March Release

1. Added additional indexes to the database to improve performance
2. Resolved an issue which prevented the printing of Charts in Health Screen document templates
3. Updated Data Warehouse to support Data Import rollbacks more effectively
4. Fixed an issue which could cause delegates to be removed from a Pathology work item after saving
5. Improved performance of the book-time-slot API method
6. Added support for assigning 'Date Case Closed' via the Import Layer
7. Resolved an issue which could cause charts not to print when using 'Paginated Browser Printing'

## 3rd March Release

1. Added additional logging to Patient Portal API to help measure performance
2. Fixed an issue where template codes including question mark (?) would not resolve correctly
3. Improved performance of Enterprise Timeslots API endpoints

## 24th February Release

1. Added new Security Permissions for Viewing and Modifying documents, and separated the permission to do this from the View and Modify Medical Records permissions. Data Migration step completed to ensure all user access remained as it was
2. Fixed an issue which prevented Gauge charts from being resized
3. Fixed an issue which caused the Episode.ClinicalForm column not to populate when queried via the Report Server
4. Improved function naming for Enterprise API endpoints
5. Improved activity logging for Contract Management
6. Added initial functionality for Appointment Reservations via the Enterprise API
7. Fixed an issue which caused Prescription Duration period to be set incorrectly
8. Added support for changing Appointment Payer via the Import Layer
9. Added support for 'Reviewed' state and action item for Pathology Results worklist
10. Improved support for importing Recalls; 

- Added validation for whether a payer provides the service being imported or not
- Fixed an issue with RECALL_MONTH setting an incorrect recall frequency when used
- Ensured that recalls which are not yet due have the correct Appointment Type
- Added support for importing 'Trigger Appointment' against a Recall
11. Added support for importing New Patients with a Legal Compan
