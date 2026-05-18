import axios from 'axios'

const API = axios.create({ baseURL: 'http://localhost:8000/api' })

export const registerStudent = (formData) =>
  API.post('/students/register', formData, { headers: { 'Content-Type': 'multipart/form-data' } })

export const markAttendance = (formData) =>
  API.post('/attendance/mark', formData, { headers: { 'Content-Type': 'multipart/form-data' } })

export const getStudents = (classId) =>
  API.get(`/students?class_id=${classId}`)

export const getDashboardSummary = (classId) =>
  API.get(`/dashboard/summary?class_id=${classId}`)

export const getDashboardTrends = (classId, days = 30) =>
  API.get(`/dashboard/trends?class_id=${classId}&days=${days}`)

export const getAtRiskStudents = (classId) =>
  API.get(`/analytics/at-risk?class_id=${classId}`)

export const getStudentAnalytics = (usn) =>
  API.get(`/analytics/student/${usn}`)
