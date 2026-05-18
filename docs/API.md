# SmartAttend API Reference

## Students
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/students/register | Register student + face photo |
| GET | /api/students?class_id=X | List all students in class |

## Attendance
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/attendance/mark | Upload classroom photo, auto-mark |
| GET | /api/attendance/history?class_id=X | Get history |

## Dashboard
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/dashboard/summary?class_id=X | Today's summary stats |
| GET | /api/dashboard/trends?class_id=X&days=30 | Trend chart data |

## Analytics
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/analytics/at-risk?class_id=X | Students below threshold |
| GET | /api/analytics/student/:usn | Individual student report |
