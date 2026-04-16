# Calendar API Contracts

## GET /api/calendars
Returns paged result:
```json
{
  "items": [],
  "page": 1,
  "pageSize": 10,
  "totalCount": 0
}
```

## GET /api/calendars/{id}
Returns one calendar.

## POST /api/calendars
Creates a calendar.

## PUT /api/calendars/{id}
Updates a calendar.

## DELETE /api/calendars/{id}
Deletes a calendar if it has no events.
