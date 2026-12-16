Build a task management REST API with Python, FastAPI and PostgreSQL. Use Swagger UI or Postman to try each feature locally. No frontend or paid AI service is required.

## How to use this checklist

Work through **25 modules in 42 steps**. The M number identifies the module. Read the technical concepts and the check beneath them, write your own implementation, then test it. Mark a row complete when the check passes and you can explain the design without notes.

## Milestones

- **M01 to M05** · Create, validate and persist tasks across restarts.
- **M06 to M08** · Sign in and prove each account’s tasks stay private.
- **M09 to M12** · Organize, search and paginate tasks.
- **M13 to M16** · Schedule reminders, repeat tasks, track changes and share projects.
- **M17 to M21** · Add caching, queued notifications, live updates and rate limits. Measure query performance.
- **M22 to M25** · Expand the tests, package the services, automate checks and demonstrate the API.

## Development checklist

Development Checklist

TaskFlow | Task Management System
0 of 42 tasks complete at export · Open in Notion

Build a task management REST API with Python, FastAPI and PostgreSQL. Use Swagger UI or Postman to try each feature locally. No frontend or paid AI service is required.
How to use this checklist
Work through 25 modules in 42 steps. The M number identifies the module. Read the technical concepts and the check beneath them, write your own implementation, then test it. Mark a task complete when the check passes and you can explain the design without notes.

For each module, test the expected result and an edge case, then review your code. Practice explaining one design decision as you would in an interview.
Milestones
- M01 to M05 · Create, validate and persist tasks across restarts.
- M06 to M08 · Sign in and prove each account’s tasks stay private.
- M09 to M12 · Organize, search and paginate tasks.
- M13 to M16 · Schedule reminders, repeat tasks, track changes and share projects.
- M17 to M21 · Add caching, queued notifications, live updates and rate limits. Measure query performance.
- M22 to M25 · Expand the tests, package the services, automate checks and demonstrate the API.
Development checklist
M01 · Project setup
- [x] 01. Set up FastAPI and a health check
  Concepts · Virtual environments, routing, Pytest
  Acceptance criteria · Start the app in a fresh environment. GET /health returns 200 and a test confirms the response.
M02 · Task CRUD
- [ ] 02. Create and read tasks in memory
  Concepts · POST, GET, resource IDs
  Acceptance criteria · Create two tasks with distinct IDs and 201 responses. Retrieve each by ID and list both.
- [ ] 03. Update and delete tasks
  Concepts · PATCH, DELETE, HTTP errors
  Acceptance criteria · Change one field without losing others. Delete the task with 204 and confirm a later read returns 404.
M03 · Request validation
- [ ] 04. Validate task input
  Concepts · Pydantic, enums, defaults
  Acceptance criteria · Reject blank titles and invalid priorities with 422. Accept low, medium or high. Allow an optional description and due date. Default completed to false.
M04 · Database integration
- [ ] 05. Store tasks in PostgreSQL
  Concepts · SQLAlchemy models, primary keys
  Acceptance criteria · Replace in-memory storage. Confirm an existing task survives an API restart.
- [ ] 06. Manage database sessions
  Concepts · FastAPI dependencies, commits, rollbacks
  Acceptance criteria · Close each request’s session. Force a failed write and verify the next request succeeds without partial data.
M05 · Database migrations
- [ ] 07. Version the database schema
  Concepts · Alembic, migrations
  Acceptance criteria · Build an empty test database from migrations. Downgrade and reapply the latest migration in that test database.
M06 · User registration
- [ ] 08. Register users
  Concepts · Password hashing, unique constraints
  Acceptance criteria · Register a user and reject duplicate email addresses. Verify responses omit credentials and stored passwords are hashed.
M07 · Login and logout
- [ ] 09. Sign in and authenticate requests
  Concepts · JWT, token expiry, bearer authentication
  Acceptance criteria · Issue a token for valid credentials. Reject missing, altered and expired tokens on a protected route.
- [ ] 10. Log out and revoke tokens
  Concepts · Token identifiers, revocation, expiry
  Acceptance criteria · Log out, replay the token and verify a 401. Confirm another session still works.
M08 · Private tasks
- [ ] 11. Assign tasks to the signed-in user
  Concepts · Dependency injection, foreign keys
  Acceptance criteria · Derive ownership from the authenticated user. List only their tasks and ignore or reject a supplied owner ID.
- [ ] 12. Enforce private task access
  Concepts · Object-level authorization, negative tests
  Acceptance criteria · Use a second account to attempt reading, changing and deleting a private task. Verify all three fail and the task stays intact.
M09 · Projects and subtasks
- [ ] 13. Organize tasks into projects
  Concepts · One-to-many relationships, foreign keys
  Acceptance criteria · Create two projects, move a task between them and verify the lists. Reject moves into another user’s private project.
- [ ] 14. Support subtasks
  Concepts · Self-referencing relationships, cycle detection
  Acceptance criteria · Attach a child to a parent. Reject self-parenting and attempts to place a parent under its descendant.
M10 · Labels and categories
- [ ] 15. Add labels and categories
  Concepts · Many-to-many joins, uniqueness
  Acceptance criteria · Attach two labels to one task and reuse a label on another. Removing one association leaves the other intact.
M11 · Search, filtering and sorting
- [ ] 16. Search and filter tasks
  Concepts · Parameterized queries, SQLAlchemy filters
  Acceptance criteria · Combine title search, completion status, priority and due date filters. Verify private tasks stay hidden.
- [ ] 17. Sort results consistently
  Concepts · ORDER BY, allowlists, tie-breakers
  Acceptance criteria · Sort by due date or priority with ID as a tie-breaker. Reject unknown sort fields.
M12 · Pagination
- [ ] 18. Paginate task lists
  Concepts · Limit, offset, page size bounds
  Acceptance criteria · Fetch two pages from an unchanged dataset. Verify no overlap and reject invalid page sizes.
M13 · Task reminders
- [ ] 19. Schedule task reminders
  Concepts · Background jobs, time zones, UTC
  Acceptance criteria · Schedule a reminder and confirm it appears once in a local notification log at the expected time using a test clock.
- [ ] 20. Reschedule and cancel reminders
  Concepts · Job lifecycle, idempotency
  Acceptance criteria · Change the due time and confirm the old job stays silent. Complete the task and verify the new reminder is cancelled.
M14 · Recurring tasks
- [ ] 21. Generate recurring tasks
  Concepts · Date arithmetic, recurrence rules
  Acceptance criteria · Complete daily and weekly tasks and verify the next dates across a month boundary. Retrying completion must create no duplicate.
M15 · Activity history
- [ ] 22. Record task history
  Concepts · Audit logs, transactions
  Acceptance criteria · Record actor, action and timestamp for edits. Roll back a failed edit and confirm its history entry also rolls back.
M16 · Shared projects
- [ ] 23. Invite project members
  Concepts · Membership tables, uniqueness
  Acceptance criteria · Add a member once, reject duplicate membership and confirm removing them revokes access.
- [ ] 24. Enforce project roles
  Concepts · Role-based access control
  Acceptance criteria · Verify viewers can read, editors can change tasks and only owners can manage members. Test each forbidden action.
M17 · Caching
- [ ] 25. Cache task lists in Redis
  Concepts · Cache keys, TTL, cache-aside
  Acceptance criteria · Repeat a query and verify a cache hit. Separate users, filters and pages, and check permissions before returning cached results.
- [ ] 26. Keep cached results current
  Concepts · Invalidation, fallback behavior
  Acceptance criteria · Update a task and verify the next list reflects it. Revoke access and verify cached data stays private. Test with Redis offline.
M18 · Notification system
- [ ] 27. Queue reminder notifications
  Concepts · Celery, RabbitMQ, workers
  Acceptance criteria · Dispatch reminders to a worker. Pause the worker, queue a reminder and confirm it runs after the worker resumes.
- [ ] 28. Handle failed deliveries
  Concepts · Retries, backoff, deduplication
  Acceptance criteria · Simulate a temporary failure. Verify eventual success produces one notification and permanent failures stop after a bounded number of attempts.
M19 · Real-time updates
- [ ] 29. Stream project updates
  Concepts · WebSockets, authenticated subscriptions
  Acceptance criteria · Connect two members and verify an edit reaches both. Reject outsiders and stop sending updates to removed members.
M20 · Rate limiting
- [ ] 30. Limit excessive requests
  Concepts · Rate limiting, Redis counters, HTTP 429
  Acceptance criteria · Exceed the configured limit and verify 429. Confirm another user can proceed and the first user regains access after the window.
M21 · Query optimization
- [ ] 31. Measure slow task queries
  Concepts · PostgreSQL EXPLAIN ANALYZE, indexes
  Acceptance criteria · Seed realistic test data. Compare the same filtered query before and after indexing and record whether the plan improved.
- [ ] 32. Remove repeated database queries
  Concepts · ORM eager loading, N+1 detection
  Acceptance criteria · Count SQL queries while listing tasks with labels. Show the query count stays bounded as the page grows.
M22 · Automated testing
- [ ] 33. Consolidate unit tests
  Concepts · Pytest fixtures, parametrization, mocks
  Acceptance criteria · Cover invalid input, recurrence boundaries and failed notifications without relying on a live clock or external service.
- [ ] 34. Test the complete API workflow
  Concepts · Integration testing, dependency overrides
  Acceptance criteria · Register, sign in, create, share, complete and delete a task against an isolated test database. Run twice without leftover state.
M23 · Containerization
- [ ] 35. Containerize the API
  Concepts · Dockerfile, dependency management
  Acceptance criteria · Build the image from a clean checkout and confirm the container responds to the health check without a host Python installation.
- [ ] 36. Run all services locally
  Concepts · Docker Compose, volumes, health checks
  Acceptance criteria · Start the API, database, Redis, RabbitMQ and worker together. Apply migrations and verify tasks survive a restart.
M24 · CI/CD
- [ ] 37. Run checks on pull requests
  Concepts · GitHub Actions, continuous integration
  Acceptance criteria · Run linting and tests on pull requests. Demonstrate a failing check on a test branch and a passing check after fixing it.
- [ ] 38. Package a tested release
  Concepts · Continuous delivery, image tags
  Acceptance criteria · Build a versioned image only after checks pass. Start that image locally and run a smoke test.
M25 · Monitoring and portfolio demo
- [ ] 39. Add structured request logs
  Concepts · Request IDs, logging, redaction
  Acceptance criteria · Trace a failed request by ID and confirm passwords and bearer tokens never appear in the logs.
- [ ] 40. Check service readiness
  Concepts · Liveness, readiness, dependency checks
  Acceptance criteria · Stop PostgreSQL locally. Verify readiness fails while liveness succeeds, then confirm recovery when the database returns.
- [ ] 41. Measure API performance
  Concepts · Request counts, latency, error rates
  Acceptance criteria · Send successful and failing requests and verify the metrics reflect both without exposing user data.
- [ ] 42. Document and demonstrate TaskFlow
  Concepts · OpenAPI, README, architectural tradeoffs
  Acceptance criteria · Follow the README from a clean checkout. Demonstrate private tasks, sharing and reminders in Swagger UI and explain one design tradeoff.
