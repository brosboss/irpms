# Personnel API Documentation

## Overview

This document describes the REST API endpoints for Personnel doctype operations. All endpoints require authentication and are designed for external application integration.

## Authentication

All endpoints require authentication. Use one of the following methods:

### Option 1: API Key/Secret
```
Authorization: api_key:api_secret
```

### Option 2: Session Cookie
```
Cookie: sid=<session_id>
```

---

## Endpoints

### 1. Create Personnel

Creates a new Personnel record.

**Endpoint:** `/api/method/nacstnew.irpms_api.personnel.create_personnel`

**Method:** `POST`

**Request Body (JSON):**

```json
{
  "service_number": "12345",
  "category": "Officer",
  "personnel_name": "John Doe",
  "first_name": "John",
  "middle_name": "Michael",
  "other_names": "",
  "surname": "Doe",
  "type_of_commission": "Regular Commission",
  "course": "NDA",
  "phone_number": "08012345678",
  "phone_number_2": "08087654321",
  "remarks": "Additional notes",
  "personnel_image": "/path/to/image.jpg",
  "personnel_full_picture": "/path/to/full_picture.jpg",
  "data_import_reference": "IMPORT-001",
  "dtos": "2024-01-15",
  "personnel_unit_verified": "Unit Name"
}
```

**Required Fields:**
- `service_number` (string): Unique service number (required, unique)
- `category` (string): Personnel Category (must exist in Personnel Category doctype)
- `personnel_name` (string): Full personnel name

**Optional Fields:**
- `first_name` (string): First name
- `middle_name` (string): Middle name
- `other_names` (string): Other names
- `surname` (string): Surname
- `type_of_commission` (string): Type of Commission (must exist)
- `course` (string): Course (must exist)
- `phone_number` (string): Primary phone number
- `phone_number_2` (string): Secondary phone number
- `remarks` (string): Remarks
- `personnel_image` (string): Path to personnel image attachment
- `personnel_full_picture` (string): Path to full picture attachment
- `data_import_reference` (string): Reference for data import
- `dtos` (string): Date TOS (YYYY-MM-DD format)
- `personnel_unit_verified` (string): Verified Unit (must exist in Unit doctype)

**Success Response:**

```json
{
  "success": true,
  "message": "Personnel record '12345' created successfully",
  "document": {
    "name": "12345",
    "service_number": "12345",
    "personnel_name": "JOHN DOE",
    "category": "Officer"
  }
}
```

**Error Response:**

```json
{
  "success": false,
  "error": "Error message describing what went wrong"
}
```

**Common Error Messages:**
- `Missing required fields: service_number, category, personnel_name`
- `Personnel with service number '12345' already exists`
- `Personnel Category 'InvalidCategory' does not exist`
- `Type of Commission 'InvalidType' does not exist`
- `Course 'InvalidCourse' does not exist`
- `Unit 'InvalidUnit' does not exist`
- `Validation error: [specific validation message]`
- `Duplicate entry: [duplicate field information]`

**Notes:**
- All name fields (first_name, middle_name, other_names, surname, personnel_name) are automatically converted to UPPERCASE
- The `service_number` must be unique across all Personnel records
- Linked fields (category, type_of_commission, course, personnel_unit_verified) must reference existing records
- Date fields should be in YYYY-MM-DD format

---

## Postman Testing

### Step 1: Set up Authentication

1. **Option A: Using API Key/Secret**
   - Go to your Frappe site
   - Navigate to User settings → API Access
   - Generate API Key and API Secret
   - In Postman, go to Authorization tab
   - Select "Basic Auth" or add header:
     - `Authorization: api_key:api_secret`

2. **Option B: Using Session Cookie**
   - Login to your Frappe site in a browser
   - Open Developer Tools → Application/Storage → Cookies
   - Copy the `sid` cookie value
   - In Postman, add a header:
     - `Cookie: sid=<your_session_id>`

### Step 2: Configure Request

1. **Method:** Select `POST`
2. **URL:** 
   ```
   http://your-site-url/api/method/nacstnew.irpms_api.personnel.create_personnel
   ```
   Replace `your-site-url` with your actual Frappe site URL.

3. **Headers:**
   - `Content-Type: application/json`
   - Add authentication header (from Step 1)

4. **Body:**
   - Select `raw`
   - Select `JSON` from dropdown
   - Enter JSON payload (see Request Body example above)

### Step 3: Send Request

Click "Send" and check the response.

### Example Request (cURL)

```bash
curl -X POST \
  'http://your-site-url/api/method/nacstnew.irpms_api.personnel.create_personnel' \
  -H 'Content-Type: application/json' \
  -H 'Authorization: api_key:api_secret' \
  -d '{
    "service_number": "12345",
    "category": "Officer",
    "personnel_name": "John Doe",
    "first_name": "John",
    "surname": "Doe",
    "phone_number": "08012345678"
  }'
```

---

## Field Validation Rules

### Service Number
- Required: Yes
- Unique: Yes
- Format: Any string (no spaces recommended)
- Example: "12345", "NA/12345"

### Category
- Required: Yes
- Type: Link to "Personnel Category"
- Must exist in Personnel Category doctype
- Example: "Officer", "Soldier"

### Personnel Name
- Required: Yes
- Format: Any string (automatically converted to uppercase)
- Example: "John Doe" → stored as "JOHN DOE"

### Name Fields (first_name, middle_name, other_names, surname)
- Required: No
- Format: Any string (automatically converted to uppercase)
- Example: "John" → stored as "JOHN"

### Type of Commission
- Required: No
- Type: Link to "Type of Commission"
- Must exist in Type of Commission doctype

### Course
- Required: No
- Type: Link to "Course"
- Must exist in Course doctype

### Phone Numbers
- Required: No
- Format: Any string (typically numeric)
- Example: "08012345678"

### Date Fields (dtos)
- Required: No
- Format: YYYY-MM-DD
- Example: "2024-01-15"

### Unit (personnel_unit_verified)
- Required: No
- Type: Link to "Unit"
- Must exist in Unit doctype

---

## Additional Endpoints (Coming Soon)

The following endpoints will be added:
- `update_personnel`: Update an existing Personnel record
- `get_personnel`: Get Personnel record details
- `list_personnel`: List Personnel records with filters
- `delete_personnel`: Delete a Personnel record (if permissions allow)




