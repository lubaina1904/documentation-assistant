# API Documentation

## Module: auth

Authentication module providing user authentication, token generation, and authorization decorators.

### Class: `AuthManager`

Manages authentication and authorization for the application. Handles user sessions, token generation, and validation.

**Methods:**

#### `__init__(self, secret_key, token_expiry)`

Initialize the AuthManager with configuration.

**Parameters:**
- `self`
- `secret_key`
- `token_expiry`

---

#### `login(self, username, password)`

Authenticate a user and return a JWT token. Validates credentials against the database and generates a secure token with expiration.

**Parameters:**
- `self`
- `username`
- `password`

**Returns:** `str`

---

#### `logout(self, token)`

Invalidate a user token by adding it to the blacklist. Ensures that logged-out users cannot continue using their old tokens.

**Parameters:**
- `self`
- `token`

**Returns:** `bool`

---

#### `verify_token(self, token)`

Verify the validity of a JWT token. Checks signature, expiration, and blacklist status.

**Parameters:**
- `self`
- `token`

**Returns:** `dict`

---

#### `refresh_token(self, old_token)`

Generate a new token from an existing valid token. Extends the user session without requiring re-authentication.

**Parameters:**
- `self`
- `old_token`

**Returns:** `str`

---

### Function: `authenticate_user(username, password)`

Authenticate a user with username and password. Checks credentials against the database with password hashing. Implements rate limiting to prevent brute force attacks.

**Parameters:**
- `username`
- `password`

**Returns:** `Optional[User]`

---

### Function: `generate_token(user_id)`

Generate a JWT token for authenticated user. Creates a signed token with user claims and expiration timestamp.

**Parameters:**
- `user_id`

**Returns:** `str`

---

### Function: `verify_token(token)`

Verify and decode a JWT token. Validates signature and expiration, returns user claims if valid.

**Parameters:**
- `token`

**Returns:** `dict`

---

### Function: `require_auth(func)`

Decorator to protect routes requiring authentication. Checks for valid token in request headers before allowing access.

**Parameters:**
- `func`

**Returns:** `callable`

---

## Module: models

Database models defining the schema for users, posts, and comments.

### Class: `User`

Represents a user in the system with authentication details and profile information.

**Methods:**

#### `__init__(self, username, email, password)`

Create a new user instance.

**Parameters:**
- `self`
- `username`
- `email`
- `password`

---

#### `set_password(self, password)`

Hash and set the user's password using bcrypt.

**Parameters:**
- `self`
- `password`

---

#### `check_password(self, password)`

Verify a password against the stored hash.

**Parameters:**
- `self`
- `password`

**Returns:** `bool`

---

#### `to_dict(self)`

Convert user object to dictionary for JSON serialization.

**Parameters:**
- `self`

**Returns:** `dict`

---

### Class: `Post`

Represents a blog post with title, content, author, and timestamps.

**Methods:**

#### `__init__(self, title, content, author_id)`

Create a new post instance.

**Parameters:**
- `self`
- `title`
- `content`
- `author_id`

---

#### `update(self, title, content)`

Update post title and content with new values.

**Parameters:**
- `self`
- `title`
- `content`

---

#### `to_dict(self, include_author)`

Convert post to dictionary with optional author information.

**Parameters:**
- `self`
- `include_author`

**Returns:** `dict`

---

### Class: `Comment`

Represents a comment on a blog post.

**Methods:**

#### `__init__(self, content, post_id, author_id)`

Create a new comment instance.

**Parameters:**
- `self`
- `content`
- `post_id`
- `author_id`

---

#### `to_dict(self)`

Convert comment to dictionary for JSON serialization.

**Parameters:**
- `self`

**Returns:** `dict`

---

## Module: routes

API route handlers for CRUD operations on posts and comments.

### Function: `get_posts()`

Retrieve all blog posts with pagination. Returns a list of posts sorted by creation date.

**Parameters:**

**Returns:** `Response`

---

### Function: `create_post()`

Create a new blog post from request data. Validates input and saves to database.

**Parameters:**

**Returns:** `Response`

---

### Function: `update_post(post_id)`

Update an existing post by ID. Requires authentication and ownership verification.

**Parameters:**
- `post_id`

**Returns:** `Response`

---

### Function: `delete_post(post_id)`

Delete a post by ID. Requires authentication and ownership verification.

**Parameters:**
- `post_id`

**Returns:** `Response`

---

### Function: `add_comment(post_id)`

Add a comment to a specific post. Requires authentication.

**Parameters:**
- `post_id`

**Returns:** `Response`

---

## Module: utils

Utility functions for validation, sanitization, and formatting.

### Class: `Validator`

Provides validation methods for various data types and formats.

**Methods:**

#### `validate_email(email)`

Validate email address format using regex.

**Parameters:**
- `email`

**Returns:** `bool`

---

#### `validate_password(password)`

Check password meets security requirements (length, complexity).

**Parameters:**
- `password`

**Returns:** `tuple`

---

#### `validate_username(username)`

Validate username format and check availability.

**Parameters:**
- `username`

**Returns:** `bool`

---

### Function: `sanitize_input(text)`

Remove potentially dangerous HTML and scripts from user input.

**Parameters:**
- `text`

**Returns:** `str`

---

### Function: `format_date(timestamp)`

Convert timestamp to human-readable date string.

**Parameters:**
- `timestamp`

**Returns:** `str`

---

### Function: `generate_slug(title)`

Generate URL-friendly slug from post title.

**Parameters:**
- `title`

**Returns:** `str`

---