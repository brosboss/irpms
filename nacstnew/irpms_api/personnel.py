# Copyright (c) 2026, !! and contributors
# For license information, please see license.txt

"""
IRPMS Personnel API
===================
This module contains all API endpoints for Personnel doctype operations.
All endpoints are designed to be used with external applications via REST API.

Endpoints:
- create_personnel: Create a new Personnel record
- update_personnel: Update an existing Personnel record
- get_personnel: Get Personnel record details
- list_personnel: List Personnel records with filters
"""

import frappe
import json
from frappe import _
from frappe.utils import cint, cstr, nowdate


# ============================================================================
# CREATE PERSONNEL
# ============================================================================

# @frappe.whitelist(allow_guest=False, methods=["POST"])
# def create_personnel(data=None):
# 	"""
# 	API endpoint to create a new Personnel record.
	
# 	Args:
# 		data: JSON string or dict containing Personnel fields:
# 			Required:
# 				- service_number (str): Unique service number (required, unique)
# 				- category (str): Personnel Category (required)
# 				- personnel_name (str): Full personnel name (required)
			
# 			Optional:
# 				- first_name (str): First name
# 				- middle_name (str): Middle name
# 				- other_names (str): Other names
# 				- surname (str): Surname
# 				- type_of_commission (str): Type of Commission (Link)
# 				- course (str): Course (Link)
# 				- phone_number (str): Phone number
# 				- phone_number_2 (str): Secondary phone number
# 				- remarks (str): Remarks
# 				- personnel_image (str): Path to personnel image attachment
# 				- personnel_full_picture (str): Path to full picture attachment
# 				- data_import_reference (str): Reference for data import
# 				- dtos (str): Date TOS (YYYY-MM-DD format)
# 				- personnel_unit_verified (str): Verified Unit (Link)
	
# 	Returns:
# 		dict: Response with status, message, and document details
		
# 	Example:
# 		POST /api/method/nacstnew.irpms_api.personnel.create_personnel
# 		{
# 			"service_number": "12345",
# 			"category": "Officer",
# 			"personnel_name": "John Doe",
# 			"first_name": "John",
# 			"surname": "Doe",
# 			"phone_number": "08012345678"
# 		}
# 	"""
    
# 	try:
# 		# Parse data if it's a JSON string
# 		if isinstance(data, str):
# 			try:
# 				data = json.loads(data)
# 			except json.JSONDecodeError:
# 				return {
# 					"success": False,
# 					"error": "Invalid JSON format"
# 				}
		
# 		# If data is None, get from form_dict (for direct POST requests)
# 		if data is None or not isinstance(data, dict):
# 			# Get from form_dict, excluding Frappe framework keys
# 			form_data = {}
# 			for key, value in frappe.form_dict.items():
# 				if key not in ['cmd', '_']:
# 					form_data[key] = value
			
# 			# If form_dict has a 'data' key with JSON string, parse it
# 			if 'data' in frappe.form_dict:
# 				if isinstance(frappe.form_dict.get('data'), str):
# 					try:
# 						data = json.loads(frappe.form_dict.get('data'))
# 					except json.JSONDecodeError:
# 						data = form_data
# 				elif isinstance(frappe.form_dict.get('data'), dict):
# 					data = frappe.form_dict.get('data')
# 				else:
# 					data = form_data
# 			else:
# 				data = form_data
		
# 		# Validate required fields
# 		required_fields = ['service_number', 'category', 'personnel_name']
# 		missing_fields = [field for field in required_fields if not data.get(field)]
		
# 		if missing_fields:
# 			return {
# 				"success": False,
# 				"error": f"Missing required fields: {', '.join(missing_fields)}"
# 			}
		
# 		# Check if service_number already exists
# 		if frappe.db.exists("Personnel", data.get("service_number")):
# 			return {
# 				"success": False,
# 				"error": f"Personnel with service number '{data.get('service_number')}' already exists"
# 			}
		
# 		# Validate category exists
# 		if not frappe.db.exists("Personnel Category", data.get("category")):
# 			return {
# 				"success": False,
# 				"error": f"Personnel Category '{data.get('category')}' does not exist"
# 			}
		
# 		# Create Personnel document
# 		personnel_doc = frappe.new_doc("Personnel")
		
# 		# Set required fields
# 		personnel_doc.service_number = cstr(data.get("service_number")).strip()
# 		personnel_doc.category = cstr(data.get("category")).strip()
# 		personnel_doc.personnel_name = cstr(data.get("personnel_name")).strip().upper()
		
# 		# Set optional name fields (convert to uppercase)
# 		if data.get("first_name"):
# 			personnel_doc.first_name = cstr(data.get("first_name")).strip().upper()
# 		if data.get("middle_name"):
# 			personnel_doc.middle_name = cstr(data.get("middle_name")).strip().upper()
# 		if data.get("other_names"):
# 			personnel_doc.other_names = cstr(data.get("other_names")).strip().upper()
# 		if data.get("surname"):
# 			personnel_doc.surname = cstr(data.get("surname")).strip().upper()
		
# 		# Set optional fields
# 		if data.get("type_of_commission"):
# 			# Validate type_of_commission exists
# 			if frappe.db.exists("Type of Commission", data.get("type_of_commission")):
# 				personnel_doc.type_of_commission = cstr(data.get("type_of_commission")).strip()
# 			else:
# 				return {
# 					"success": False,
# 					"error": f"Type of Commission '{data.get('type_of_commission')}' does not exist"
# 				}
		
# 		if data.get("course"):
# 			# Validate course exists
# 			if frappe.db.exists("Course", data.get("course")):
# 				personnel_doc.course = cstr(data.get("course")).strip()
# 			else:
# 				return {
# 					"success": False,
# 					"error": f"Course '{data.get('course')}' does not exist"
# 				}
		
# 		if data.get("phone_number"):
# 			personnel_doc.phone_number = cstr(data.get("phone_number")).strip()
# 		if data.get("phone_number_2"):
# 			personnel_doc.phone_number_2 = cstr(data.get("phone_number_2")).strip()
# 		if data.get("remarks"):
# 			personnel_doc.remarks = cstr(data.get("remarks")).strip()
# 		if data.get("personnel_image"):
# 			personnel_doc.personnel_image = cstr(data.get("personnel_image")).strip()
# 		if data.get("personnel_full_picture"):
# 			personnel_doc.personnel_full_picture = cstr(data.get("personnel_full_picture")).strip()
# 		if data.get("data_import_reference"):
# 			personnel_doc.data_import_reference = cstr(data.get("data_import_reference")).strip()
# 		if data.get("dtos"):
# 			personnel_doc.dtos = data.get("dtos")
# 		if data.get("personnel_unit_verified"):
# 			# Validate unit exists
# 			if frappe.db.exists("Unit", data.get("personnel_unit_verified")):
# 				personnel_doc.personnel_unit_verified = cstr(data.get("personnel_unit_verified")).strip()
# 			else:
# 				return {
# 					"success": False,
# 					"error": f"Unit '{data.get('personnel_unit_verified')}' does not exist"
# 				}
		
# 		# Insert the document
# 		personnel_doc.insert(ignore_permissions=True)
		
# 		# Commit the transaction
# 		frappe.db.commit()
		
# 		return {
# 			"success": True,
# 			"message": f"Personnel record '{personnel_doc.service_number}' created successfully",
# 			"document": {
# 				"name": personnel_doc.name,
# 				"service_number": personnel_doc.service_number,
# 				"personnel_name": personnel_doc.personnel_name,
# 				"category": personnel_doc.category
# 			}
# 		}
		
# 	except frappe.ValidationError as e:
# 		frappe.db.rollback()
# 		return {
# 			"success": False,
# 			"error": f"Validation error: {str(e)}"
# 		}
# 	except frappe.DuplicateEntryError as e:
# 		frappe.db.rollback()
# 		return {
# 			"success": False,
# 			"error": f"Duplicate entry: {str(e)}"
# 		}
# 	except Exception as e:
# 		frappe.db.rollback()
# 		frappe.log_error(
# 			f"Error in create_personnel API: {str(e)}\n{frappe.get_traceback()}",
# 			"Personnel API Error"
# 		)
# 		return {
# 			"success": False,
# 			"error": f"An error occurred: {str(e)}"
# 		}

# Copyright (c) 2026, !! and contributors
# For license information, please see license.txt

import frappe
import json
from frappe import _
from frappe.utils import cstr


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def _ensure_linked_record_exists(doctype, name, additional_data=None):
	"""
	Helper function to ensure a linked record exists. Creates it if it doesn't.
	
	Args:
		doctype: The doctype name
		name: The name/value of the record
		additional_data: Dict of additional fields to set when creating
	
	Returns:
		bool: True if record exists or was created successfully, False otherwise
	"""
	if not name:
		return False
	
	name = cstr(name).strip()
	
	# Check if record already exists
	if frappe.db.exists(doctype, name):
		return True
	
	# Auto-create the record based on doctype
	try:
		doc = frappe.new_doc(doctype)
		
		if doctype == "Personnel Category":
			doc.personnel_category = name.upper()
		
		elif doctype == "Type of Commission":
			doc.type_of_commission = name.upper()
		
		elif doctype == "Course":
			doc.course = name.upper()
			# Course requires personnel_category
			if additional_data and additional_data.get("personnel_category"):
				personnel_category = cstr(additional_data.get("personnel_category")).strip().upper()
				# Ensure personnel_category exists first
				_ensure_linked_record_exists("Personnel Category", personnel_category)
				doc.personnel_category = personnel_category
			else:
				# Cannot create Course without personnel_category
				frappe.log_error(
					f"Cannot auto-create Course '{name}' without personnel_category",
					"Personnel API Auto-Create Error"
				)
				return False
		
		elif doctype == "Unit":
			doc.unit = name.upper()
			# Unit requires unit_location (State)
			if additional_data and additional_data.get("unit_location"):
				# Validate unit_location exists
				if frappe.db.exists("State", additional_data.get("unit_location")):
					doc.unit_location = additional_data.get("unit_location")
				else:
					frappe.log_error(
						f"Cannot auto-create Unit '{name}' - State '{additional_data.get('unit_location')}' does not exist",
						"Personnel API Auto-Create Error"
					)
					return False
			else:
				# Cannot create Unit without unit_location
				frappe.log_error(
					f"Cannot auto-create Unit '{name}' without unit_location",
					"Personnel API Auto-Create Error"
				)
				return False
		
		else:
			# Unknown doctype, cannot auto-create
			return False
		
		# Insert the document
		doc.insert(ignore_permissions=True)
		frappe.db.commit()
		
		return True
		
	except Exception as e:
		frappe.log_error(
			f"Error auto-creating {doctype} '{name}': {str(e)}\n{frappe.get_traceback()}",
			"Personnel API Auto-Create Error"
		)
		return False


# ============================================================================
# CREATE PERSONNEL
# ============================================================================

@frappe.whitelist(allow_guest=False, methods=["POST"])
def create_personnel(data=None):
	"""
	API endpoint to create a new Personnel record.
	Automatically creates linked records (Personnel Category, Type of Commission, Course, Unit) if they don't exist.
	"""
	try:
		# 1. Parse Input Data
		if isinstance(data, str):
			data = json.loads(data)
		
		if not data:
			data = frappe.form_dict.get('data')
			if isinstance(data, str):
				data = json.loads(data)
			elif not data:
				data = {k: v for k, v in frappe.form_dict.items() if k not in ['cmd', '_']}

		# 2. Required Field Validation
		required_fields = ['service_number', 'category', 'personnel_name']
		missing = [f for f in required_fields if not data.get(f)]
		if missing:
			frappe.response["http_status_code"] = 400  # Bad Request
			return {"success": False, "error": f"Missing required fields: {', '.join(missing)}"}

		# 3. Conflict Validation (Service Number must be unique)
		if frappe.db.exists("Personnel", data.get("service_number")):
			frappe.response["http_status_code"] = 409  # Conflict
			return {"success": False, "error": f"Personnel with service number '{data.get('service_number')}' already exists"}
		
		# 4. Auto-create linked records if they don't exist
		created_records = []
		
		# Category (required)
		category = cstr(data.get("category")).strip().upper()
		if not frappe.db.exists("Personnel Category", category):
			if _ensure_linked_record_exists("Personnel Category", category):
				created_records.append(f"Personnel Category: {category}")
			else:
				frappe.response["http_status_code"] = 500
				return {"success": False, "error": f"Failed to create Personnel Category '{category}'"}
		
		# Type of Commission (optional)
		if data.get("type_of_commission"):
			type_of_commission = cstr(data.get("type_of_commission")).strip().upper()
			if not frappe.db.exists("Type of Commission", type_of_commission):
				if _ensure_linked_record_exists("Type of Commission", type_of_commission):
					created_records.append(f"Type of Commission: {type_of_commission}")
		
		# Course (optional, but requires personnel_category)
		if data.get("course"):
			course = cstr(data.get("course")).strip().upper()
			if not frappe.db.exists("Course", course):
				additional_data = {"personnel_category": category}
				if _ensure_linked_record_exists("Course", course, additional_data):
					created_records.append(f"Course: {course}")
				else:
					frappe.response["http_status_code"] = 500
					return {"success": False, "error": f"Failed to create Course '{course}'. Ensure personnel_category is valid."}
		
		# Unit (optional, but requires unit_location)
		if data.get("personnel_unit_verified"):
			unit = cstr(data.get("personnel_unit_verified")).strip().upper()
			if not frappe.db.exists("Unit", unit):
				# Check if unit_location is provided
				unit_location = data.get("unit_location")
				if unit_location:
					additional_data = {"unit_location": unit_location}
					if _ensure_linked_record_exists("Unit", unit, additional_data):
						created_records.append(f"Unit: {unit}")
					else:
						frappe.response["http_status_code"] = 500
						return {"success": False, "error": f"Failed to create Unit '{unit}'. Ensure unit_location (State) is valid."}
				else:
					frappe.response["http_status_code"] = 400
					return {"success": False, "error": f"Cannot auto-create Unit '{unit}' without unit_location (State). Please provide unit_location in the request."}

		# 5. Document Creation
		personnel_doc = frappe.new_doc("Personnel")

		# Upper Case Mapping
		upper_fields = ['service_number', 'category', 'personnel_name', 'first_name', 'middle_name', 'other_names', 'surname']
		for field in upper_fields:
			if data.get(field):
				personnel_doc.set(field, cstr(data.get(field)).strip().upper())

		# Standard Mapping
		standard_fields = [
			'phone_number', 'phone_number_2', 'remarks', 'personnel_image', 
			'personnel_full_picture', 'data_import_reference', 'dtos', 
			'type_of_commission', 'course', 'personnel_unit_verified'
		]
		for field in standard_fields:
			if data.get(field):
				personnel_doc.set(field, cstr(data.get(field)).strip().upper() if field in ['type_of_commission', 'course', 'personnel_unit_verified'] else data.get(field))

		# 6. Save
		personnel_doc.insert(ignore_permissions=True)
		frappe.db.commit()
		
		# Success Response
		response = {
			"success": True,
			"message": f"Personnel record '{personnel_doc.service_number}' created successfully",
			"document": {
				"name": personnel_doc.name,
				"service_number": personnel_doc.service_number
			}
		}
		
		# Add info about auto-created records
		if created_records:
			response["auto_created_records"] = created_records
			response["message"] += f". Auto-created: {', '.join(created_records)}"
		
		return response
        
	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "Personnel API Error")
		frappe.response["http_status_code"] = 500 # Server Error
		return {"success": False, "error": str(e)}
