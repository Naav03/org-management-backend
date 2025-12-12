# Design Notes

- The service uses a master database to store metadata about organizations.
- Each organization gets a dynamic collection named `org_<sanitized_name>`.
- Admin credentials are stored in `admins` collection with bcrypt hashed passwords.
- JWT tokens are issued on admin login and include `admin_id` and `org_id`.
- Update (rename) operation creates new collection, copies documents, and drops old.
- Delete operation requires valid JWT and checks admin ownership.