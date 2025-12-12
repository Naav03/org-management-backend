# Organization Management Service — Backend Intern Assignment

A complete backend service implementing multi-tenant organization management using **FastAPI** and **MongoDB**, fulfilling all requirements outlined in the assignment PDF.

---

## 🏗️ Overview

This backend system allows:

- Creating organizations  
- Managing dynamic collections per organization  
- Secure admin authentication  
- Updating and deleting organizations  
- Maintaining a **Master Database** for global metadata  

Built using **FastAPI (Python)** with **Motor (async MongoDB driver)**.

---

## 🧱 Tech Stack

**Backend Framework**
- FastAPI (Python)

**Database**
- MongoDB (Motor async driver)

**Authentication**
- JWT (JSON Web Tokens)
- Password hashing using bcrypt (Passlib)

**Deployment Ready Tools**
- Docker
- Docker Compose
- Uvicorn server

---

## 🎯 Functional Requirements (Implemented)

### 1. Create Organization
**Endpoint:** `POST /org/create`  
Creates:
- A new org entry in the master DB  
- A dynamic collection for that org (`org_<orgname>`)  
- An admin user with hashed password  

Duplicate organization names are prevented.

### 2. Get Organization by Name
**Endpoint:** `GET /org/get_by_name`  
Returns:
- Organization name  
- Collection name  
- Admin email  
- Organization ID  

If org does not exist → returns error.

### 3. Update Organization
**Endpoint:** `PUT /org/update`  
Supports:
- Renaming organization  
- Updating admin email  
- Changing admin password  

If org is renamed:
- A new collection is created
- All existing data is copied over
- Old collection is deleted

### 4. Delete Organization
**Endpoint:** `DELETE /org/delete`  
Requires:
- Valid admin JWT

Deletes:
- Organization collection  
- Admin user  
- Metadata in master DB  

### 5. Admin Login
**Endpoint:** `POST /admin/login`  
Authenticate admin → returns JWT containing:
- `admin_id`  
- `org_id`  
- `org_name`  

Invalid login → unauthorized error.

---

## 🛢️ Master Database Structure

### `organizations` collection:
```
{
  _id: ObjectId,
  organization_name: "Acme",
  collection_name: "org_acme",
  admin_user_id: ObjectId,
  created_at: <timestamp>
}
```

### `admins` collection:
```
{
  _id: ObjectId,
  email: "admin@acme.com",
  password: "<bcrypt hashed>"
}
```



## 🧩 Dynamic Collections

Each organization gets its own collection:

```
org_<sanitized_org_name>
```



## 🔐 Authentication

All protected endpoints require:

```
Authorization: Bearer <token>
```

JWT contains:
- admin_id  
- org_name  
- org_id  

Passwords are hashed with **bcrypt**.


## 🚀 How to Run the Application

### Option A — Docker Compose (Recommended)
```
docker-compose up --build
```

Server runs at:

```
http://localhost:8000
```

Interactive docs:

```
http://localhost:8000/docs
```

### Option B — Local (without Docker)

1. Install dependencies
```
pip install -r requirements.txt
```

2. Create `.env` file (copy from `.env.example`)
```
MONGO_URI=mongodb://localhost:27017
MASTER_DB=master_db
JWT_SECRET=your_secret_here
JWT_ALGORITHM=HS256
JWT_EXPIRES_MINUTES=1440
```

3. Start app
```
uvicorn app.main:app --reload
```



## 📦 API Endpoints

| Method | Route | Description |
|--------|--------|-------------|
| POST | `/org/create` | Create new organization |
| GET | `/org/get_by_name` | Fetch organization metadata |
| POST | `/admin/login` | Login admin & get token |
| PUT | `/org/update` | Update org metadata |
| DELETE | `/org/delete` | Delete organization |



## 🧠 Assumptions Made

- Single MongoDB instance is used (assignment didn’t require sharding).
- Organization collections are created inside the same DB for simplicity.
- Admin belongs to exactly one organization.
- Data copying on rename is allowed (reinforced by assignment).
- No rate-limiting, throttling, or deep audit logging required.


## 🗺️ High-level Architecture Diagram

See `arch_diagram.png` in the repo root.



## 💡 Design Choices & Trade-offs

**Why FastAPI?**
- High performance, async support, easy docs.

**Why MongoDB?**
- No migrations, dynamic collection creation, simple for multi-tenant collections.

**Trade-offs**
- Same DB for all orgs reduces isolation.
- Renaming orgs requires data copy (costly for big datasets).
- Many collections may require careful resource planning.

**Better Scalable Architecture**
- One DB per org, or separate clusters for very large tenants.
- Use message queues for long-running operations (e.g., collection cloning).
- Add centralized Auth service and API Gateway.
