# Habits CRUD Walkthrough

## 1. Auth: register + login (userD)

### Register userD

```bash
# paste your /auth/register for userD here
# including response
curl -X POST http://127.0.0.1:5000/auth/register   -H "Content-Type: application/json"   -d '{
    "username": "userE",
    "password": "userEpassword"
  }'
{"id":15,"username":"userE"}

Login userD
Bash

# paste your /auth/login for userD here
# including response with access_token
curl -X POST http://127.0.0.1:5000/auth/login   -H "Content-Type: application/json"   -d '{
    "username": "userE",
    "password": "userEpassword"
  }'
{"access_token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"}


2. Owner CRUD for habits (userD)
Create habit
Bash

# POST /habits as userD
# include JSON body and full JSON response
curl -X POST http://127.0.0.1:5000/habits \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Read 5 pages",
    "description": "Book of your choice",
    "time_of_day": "night",
    "date": "2026-12-11"
  }'
{"date":"2026-12-11","description":"Book of your choice","id":9,"name":"Read 5 pages","time_of_day":"night","user_id":15}

Read habit
Bash

# GET /habits/<id> as userD
# include -i output with 200 status and body
curl -i http://127.0.0.1:5000/habits/9 \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.15.2
Date: Fri, 11 Dec 2026 04:27:50 GMT
Content-Type: application/json
Content-Length: 122
Connection: close

{"date":"2026-12-11","description":"Book of your choice","id":9,"name":"Read 5 pages","time_of_day":"night","user_id":15}

Update habit
Bash

# PUT /habits/<id> as userD
# include updated fields and response
curl -X PUT http://127.0.0.1:5000/habits/9 \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Read 10 pages",
    "description": "Updated description",
    "time_of_day": "night",
    "date": "2026-12-11"
  }'
{"date":"2026-12-11","description":"Updated description","id":9,"name":"Read 10 pages","time_of_day":"night","user_id":15}

Delete habit
Bash

# DELETE /habits/<id> as userD
# include success message
curl -X DELETE http://127.0.0.1:5000/habits/9 \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"
{"message":"Habit deleted successfully"}

Read after delete (missing habit)
Bash

# GET /habits/<id> as userD
# show 404 response and error body

3. Resource ownership (userD vs userC)
Create habit as userD
Bash

# POST /habits as userD to create habit id=<X>
curl -i http://127.0.0.1:5000/habits/9 \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"
HTTP/1.1 404 NOT FOUND
Server: Werkzeug/3.1.9 Python/3.15.2
Date: Fri, 11 Dec 2026 04:34:16 GMT
Content-Type: application/json
Content-Length: 59
Connection: close

{"error":{"code":"not_found","message":"habit not found"}}

Non-owner GET as userC
Bash

# GET /habits/<X> with userC token
# show 403 forbidden
curl -i http://127.0.0.1:5000/habits/7   -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"
HTTP/1.1 403 FORBIDDEN
Server: Werkzeug/3.1.9 Python/3.15.2
Date: Fri, 11 Dec 2026 04:35:05 GMT
Content-Type: application/json
Content-Length: 72
Connection: close

{"error":{"code":"forbidden","message":"you cannot access this habit"}}

Non-owner PUT as userC
Bash

# PUT /habits/<X> with userC token
# show 403 forbidden
curl -X PUT http://127.0.0.1:5000/habits/7   -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"   -H "Content-Type: application/json"   -d '{
    "name": "Read 10 pages",
    "description": "Updated description",
    "time_of_day": "night",
    "date": "2026-12-11"
  }'
{"error":{"code":"forbidden","message":"you cannot access this habit"}}

Non-owner DELETE as userC
Bash

# DELETE /habits/<X> with userC token
# show 403 forbidden
curl -X DELETE http://127.0.0.1:5000/habits/7   -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"
{"error":{"code":"forbidden","message":"you cannot access this habit"}}

4. Admin-only route
Normal user → forbidden
Bash

# GET /auth/ping (your admin-only endpoint) with user token
# show 403 forbidden and error body
curl -i http://127.0.0.1:5000/auth/ping \
> -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"
HTTP/1.1 403 FORBIDDEN
Server: Werkzeug/3.1.9 Python/3.15.2
Date: Fri, 11 Dec 2026 04:37:35 GMT
Content-Type: application/json
Content-Length: 80
Connection: close

{"error":{"code":"forbidden","message":"user does not have the required role"}}

Admin user → allowed
Bash

# /auth/login as admin (role=admin) + token

# GET /auth/ping with admin token
# show 200 OK and "pong"
curl -i http://127.0.0.1:5000/auth/ping -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNCIsInJvbGUiOiJhZG1pbiIsImV4cCI6MTc5Njk2NDcxNH0.vO40emv5e1d9zmKssxLdkNGCWHgFUSr4e6Bwe-kB8XE"
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.15.2
Date: Fri, 11 Dec 2026 04:38:12 GMT
Content-Type: application/json
Content-Length: 19
Connection: close

{"message":"pong"}

5. Paginated list (GET /habits)
User with no habits
Bash

# GET /habits as userC (for example)
# show habits: [], page, pages, per_page, total
curl -i http://127.0.0.1:5000/habits \
> -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxNSIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzOTc0fQ.Dj4oqpD_6H0ZNpOWGBdFg550ICz6xC38Dshze_Ay64U"
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.15.2
Date: Fri, 11 Dec 2026 04:39:21 GMT
Content-Type: application/json
Content-Length: 57
Connection: close

{"habits":[],"page":1,"pages":0,"per_page":15,"total":0}

User with habits
Bash

# GET /habits as userA
# show only habits with user_id = userA.id
# and pagination metadata (page, pages, per_page, total)
curl -i http://127.0.0.1:5000/habits -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMCIsInJvbGUiOiJ1c2VyIiwiZXhwIjoxNzk2OTYzNTIyfQ.9s5qOWxa8q6VzZK9HZL2UvQYJYGT00jYX9PbSf7-NUw"
HTTP/1.1 200 OK
Server: Werkzeug/3.1.9 Python/3.15.2
Date: Fri, 11 Dec 2026 04:17:18 GMT
Content-Type: application/json
Content-Length: 420
Connection: close

{"habits":[{"date":"2026-12-10","description":"Run 3 miles","id":4,"name":"Exercise - Run","time_of_day":"night","user_id":10},{"date":"2026-12-11","description":"Drink 5 glasses","id":6,"name":"Drink some water","time_of_day":"afternoon","user_id":10},{"date":"2026-12-12","description":"2 lessons done","id":7,"name":"Coding homework","time_of_day":"morning","user_id":10}],"page":1,"pages":1,"per_page":15,"total":3}


