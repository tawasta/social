[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Pre-commit Status](https://github.com/tawasta/social/actions/workflows/pre-commit.yml/badge.svg?branch=17.0)](https://github.com/tawasta/social/actions/workflows/pre-commit.yml?query=branch%3A17.0)
[![Build Status](https://github.com/tawasta/social/actions/workflows/test.yml/badge.svg?branch=17.0)](https://github.com/tawasta/social/actions/workflows/test.yml?query=branch%3A17.0)

Social
======
Odoo Social Addons

[//]: # (addons)

Available addons
----------------
addon | version | maintainers | summary
--- | --- | --- | ---
[mail_access_link_account_move_internal_users_only](mail_access_link_account_move_internal_users_only/) | 17.0.1.0.0 |  | Hide the 'View invoice' link in emails from other recipients
[mail_access_link_purchase_order_always_hidden](mail_access_link_purchase_order_always_hidden/) | 17.0.1.0.0 |  | Hide the access link in PO emails from all recipients
[mail_access_link_sale_order_always_hidden](mail_access_link_sale_order_always_hidden/) | 17.0.1.0.0 |  | Hide the access link in SO emails from all recipients
[mail_always_enable_log_note_in_chatter](mail_always_enable_log_note_in_chatter/) | 17.0.1.0.0 |  | Enable to Log note in chatter even if a user has only readonly access rights
[mail_attach_product_attachment](mail_attach_product_attachment/) | 17.0.1.0.0 |  | Use SO/PO line product attachments in mail compose
[mail_attach_product_bom_attachment](mail_attach_product_bom_attachment/) | 17.0.2.0.7 |  | Add attachment from order line product BoMs recursively
[mail_attach_product_bom_attachment_workorder](mail_attach_product_bom_attachment_workorder/) | 17.0.1.0.0 |  | Combine purchase workorders and BoM attachment fetching
[mail_autosubscribe_notify_bypass](mail_autosubscribe_notify_bypass/) | 17.0.1.0.0 |  | Model-specific way to not send autosubscribe mails
[mail_autosubscribe_notify_bypass_project_task](mail_autosubscribe_notify_bypass_project_task/) | 17.0.1.0.0 |  | Avoid sending 'You have been assigned... ' notifications from tasks
[mail_compose_attachment_preview](mail_compose_attachment_preview/) | 17.0.1.0.0 |  | Enable previewing mail composing attachments in browser
[mail_custom_headers](mail_custom_headers/) | 17.0.1.0.0 |  | Allow using custom headers when sending email
[mail_layout_custom](mail_layout_custom/) | 17.0.1.0.0 |  | Add a custom layout for mail template
[mail_layout_footer_company_registry](mail_layout_footer_company_registry/) | 17.0.1.0.0 |  | Add company registry to mail notification layouts' footer
[mail_layout_footer_remove_phone](mail_layout_footer_remove_phone/) | 17.0.1.0.0 |  | Remove company phone from mail notification layouts' footer
[mail_notification_business_id](mail_notification_business_id/) | 17.0.1.0.1 |  | Adds Business ID to mail notification
[mail_product_clauses_for_email_templates](mail_product_clauses_for_email_templates/) | 17.0.1.0.0 |  | Configure messages for products/categories that can then be appended to mails
[mail_purchase_order_amount_always_hidden](mail_purchase_order_amount_always_hidden/) | 17.0.1.0.0 |  | Hides the amount of purchase order when sending mail
[mail_recipient_lowercase_force](mail_recipient_lowercase_force/) | 17.0.1.0.0 |  | When sending mail, force recipients to be lowercase
[mail_template_name_translatable](mail_template_name_translatable/) | 17.0.1.0.0 |  | Make mail template name a translatable field
[mail_toggleable_security_setting_update_email](mail_toggleable_security_setting_update_email/) | 17.0.1.0.0 |  | Allow disabling notifications about changed login, email or password
[mail_tracking_failure_alert](mail_tracking_failure_alert/) | 17.0.1.0.0 |  | Alert user by email if message sending fails
[mail_tracking_postmark](mail_tracking_postmark/) | 17.0.1.0.0 |  | This module integrates mail_tracking events with Postmark
[mail_unfollow_link_account_move_hidden](mail_unfollow_link_account_move_hidden/) | 17.0.1.0.0 |  | Remove the 'Unfollow' link from invoice email footers
[mass_mailing_email_template](mass_mailing_email_template/) | 17.0.1.0.0 |  | Edits mass mailing email template
[mass_mailing_limited_rights_sender_group](mass_mailing_limited_rights_sender_group/) | 17.0.1.1.0 |  | Send mass mailings without seeing recipients or mailing lists
[mass_mailing_list_sync_automation](mass_mailing_list_sync_automation/) | 17.0.1.0.0 |  | Mass Mailing List Sync Automation
[mass_mailing_mailing_contact_subscription_menuitem](mass_mailing_mailing_contact_subscription_menuitem/) | 17.0.1.0.0 |  | Adds a missing menuitem to Email Marketing menu
[mass_mailing_mailing_subscription_menuitem](mass_mailing_mailing_subscription_menuitem/) | 17.0.1.0.0 |  | Adds a missing menuitem to Email Marketing menu
[mass_mailing_more_templates](mass_mailing_more_templates/) | 17.0.1.0.0 |  | Adds company themed dynamic templates to mass mailing
[mass_mailing_multi_company](mass_mailing_multi_company/) | 17.0.1.0.0 |  | Mass mailing multi company
[mass_mailing_multi_website](mass_mailing_multi_website/) | 17.0.2.0.0 |  | Mass mailing multi website
[mass_mailing_privacy_consent](mass_mailing_privacy_consent/) | 17.0.1.0.0 |  | Mass mailing privacy consent
[mass_mailing_queue_send](mass_mailing_queue_send/) | 17.0.1.2.0 |  | Send mass mailing emails with queue
[mass_mailing_recipient_limit](mass_mailing_recipient_limit/) | 17.0.1.0.0 |  | Disable mass mail sending for too many recipients
[mass_mailing_social_links_youtube](mass_mailing_social_links_youtube/) | 17.0.1.0.0 |  | Adds Youtube icon support to mass mailing blocks
[mass_mailing_subject_not_translatable](mass_mailing_subject_not_translatable/) | 17.0.1.0.0 |  | Mass mailing subject not translatable
[mass_mailing_unhide_name_field](mass_mailing_unhide_name_field/) | 17.0.1.0.0 |  | Show Mailing objects' Name field also for regular users
[mass_mailing_unsubscribe_custom_template](mass_mailing_unsubscribe_custom_template/) | 17.0.1.0.0 |  | Custom template when unsubscribing from a mass mail
[privacy_consent_fields](privacy_consent_fields/) | 17.0.1.0.0 |  | Privacy consent fields - Activity and Subject
[social_pinterest](social_pinterest/) | 17.0.1.0.0 |  | Adds Pinterest social media service to Odoo
[social_vimeo](social_vimeo/) | 17.0.1.0.1 |  | Adds Vimeo social media service to Odoo


Unported addons
---------------
addon | version | maintainers | summary
--- | --- | --- | ---
[mail_activity_high_priority_flag](mail_activity_high_priority_flag/) | 17.0.1.0.0 (unported) |  | Enables flagging activities (calls, meetings...) as high priority, and then filtering the related records (leads, tasks...) based on it.
[mail_activity_high_priority_flag_crm_lead](mail_activity_high_priority_flag_crm_lead/) | 17.0.1.0.0 (unported) |  | Show the 'Contains High Priority Activities' field in lead views

[//]: # (end addons)
