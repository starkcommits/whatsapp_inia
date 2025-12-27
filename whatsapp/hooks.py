app_name = "whatsapp"
app_title = "WhatsApp"
app_publisher = "INIA GLOBAL"
app_description = "WhatsApp SaaS"
app_email = "official@inia.co"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "whatsapp",
# 		"logo": "/assets/whatsapp/logo.png",
# 		"title": "WhatsApp",
# 		"route": "/whatsapp",
# 		"has_permission": "whatsapp.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/whatsapp/css/whatsapp.css"
# app_include_js = "/assets/whatsapp/js/whatsapp.js"

# include js, css files in header of web template
# web_include_css = "/assets/whatsapp/css/whatsapp.css"
# web_include_js = "/assets/whatsapp/js/whatsapp.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "whatsapp/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "whatsapp/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "whatsapp.utils.jinja_methods",
# 	"filters": "whatsapp.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "whatsapp.install.before_install"
# after_install = "whatsapp.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "whatsapp.uninstall.before_uninstall"
# after_uninstall = "whatsapp.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "whatsapp.utils.before_app_install"
# after_app_install = "whatsapp.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "whatsapp.utils.before_app_uninstall"
# after_app_uninstall = "whatsapp.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "whatsapp.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"whatsapp.tasks.all"
# 	],
# 	"daily": [
# 		"whatsapp.tasks.daily"
# 	],
# 	"hourly": [
# 		"whatsapp.tasks.hourly"
# 	],
# 	"weekly": [
# 		"whatsapp.tasks.weekly"
# 	],
# 	"monthly": [
# 		"whatsapp.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "whatsapp.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "whatsapp.event.get_events"
# }
override_whitelisted_methods = {
	# Instance Management
	"instance_create": "whatsapp.api.endpoints.instance_create",
	"instance_list": "whatsapp.api.endpoints.instance_list",
	"instance_get": "whatsapp.api.endpoints.instance_get",
	"instance_qr": "whatsapp.api.endpoints.instance_qr",
	"instance_status": "whatsapp.api.endpoints.instance_status",
	"instance_delete": "whatsapp.api.endpoints.instance_delete",
	"instance_logout": "whatsapp.api.endpoints.instance_logout",
	
	# Core Messaging
	"send_text": "whatsapp.api.endpoints.send_text",
	"send_media": "whatsapp.api.endpoints.send_media",
	"send_location": "whatsapp.api.endpoints.send_location",
	"send_reaction": "whatsapp.api.endpoints.send_reaction",
	"message_delete": "whatsapp.api.endpoints.delete_message",
	
	# Enhanced Messaging
	"send_reply": "whatsapp.api.endpoints.send_reply",
	"send_mention": "whatsapp.api.endpoints.send_mention",
	"message_forward": "whatsapp.api.endpoints.forward_message",
	"message_edit": "whatsapp.api.endpoints.edit_message",
	"message_pin": "whatsapp.api.endpoints.pin_message",
	"message_unpin": "whatsapp.api.endpoints.unpin_message",
	"send_viewonce": "whatsapp.api.endpoints.send_viewonce",
	"send_poll": "whatsapp.api.endpoints.send_poll",
	
	# Media Operations
	"media_download": "whatsapp.api.endpoints.download_media",
	"media_thumbnail": "whatsapp.api.endpoints.generate_thumbnail",
	"media_optimize": "whatsapp.api.endpoints.optimize_image",
	
	# Chat Management
	"chat_archive": "whatsapp.api.endpoints.archive_chat",
	"chat_mute": "whatsapp.api.endpoints.mute_chat",
	"chat_read": "whatsapp.api.endpoints.mark_read",
	"chat_pin": "whatsapp.api.endpoints.pin_chat",
	"chat_delete": "whatsapp.api.endpoints.delete_chat",
	"chat_star": "whatsapp.api.endpoints.star_message",
	"chat_disappearing": "whatsapp.api.endpoints.set_disappearing",
	"chat_history": "whatsapp.api.endpoints.chat_history",
	
	# Presence & Status
	"presence_update": "whatsapp.api.endpoints.update_presence",
	"presence_typing": "whatsapp.api.endpoints.set_typing",
	"presence_online": "whatsapp.api.endpoints.set_online",
	
	# Profile Management
	"profile_name": "whatsapp.api.endpoints.update_name",
	"profile_status": "whatsapp.api.endpoints.update_status",
	"profile_picture_update": "whatsapp.api.endpoints.update_picture",
	"profile_picture_get": "whatsapp.api.endpoints.get_picture",
	
	# Privacy Settings
	"privacy_block": "whatsapp.api.endpoints.block_user",
	"privacy_unblock": "whatsapp.api.endpoints.unblock_user",
	"privacy_blocklist": "whatsapp.api.endpoints.get_blocklist",
	"privacy_update": "whatsapp.api.endpoints.update_privacy",
	"privacy_get": "whatsapp.api.endpoints.get_privacy",
	
	# Broadcast & Stories
	"broadcast_send": "whatsapp.api.endpoints.send_broadcast",
	"status_send": "whatsapp.api.endpoints.send_status",
	
	# Group Management
	"group_create": "whatsapp.api.endpoints.create_group",
	"group_list": "whatsapp.api.endpoints.list_groups",
	"group_get": "whatsapp.api.endpoints.get_group",
	"group_subject": "whatsapp.api.endpoints.update_group_subject",
	"group_description": "whatsapp.api.endpoints.update_group_description",
	"group_participants": "whatsapp.api.endpoints.group_participants",
	"group_leave": "whatsapp.api.endpoints.leave_group",
	"group_invite": "whatsapp.api.endpoints.get_invite_code",
	
	# Utilities
	"utils_check": "whatsapp.api.endpoints.check_number",
	"utils_validate": "whatsapp.api.endpoints.validate_jid",
	"utils_format": "whatsapp.api.endpoints.format_number",
	"utils_device": "whatsapp.api.endpoints.device_info",
	
	# Advanced Features
	"advanced_link": "whatsapp.api.endpoints.send_link_preview",
	"advanced_sticker": "whatsapp.api.endpoints.send_sticker",
	"advanced_search": "whatsapp.api.endpoints.search_messages",
	"advanced_export": "whatsapp.api.endpoints.export_chat",
	
	# Health & Monitoring
	"health": "whatsapp.api.endpoints.health_check",
	"messages_get": "whatsapp.api.endpoints.get_messages",
	
	# Template & Buttons
	"send_buttons": "whatsapp.api.endpoints.send_template_buttons",
}
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "whatsapp.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["whatsapp.utils.before_request"]
# after_request = ["whatsapp.utils.after_request"]

# Job Events
# ----------
# before_job = ["whatsapp.utils.before_job"]
# after_job = ["whatsapp.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"whatsapp.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

