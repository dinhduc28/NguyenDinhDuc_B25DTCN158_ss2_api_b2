"""
**1. Endpoint hiện tại trong source code là gì?**

Endpoint hiện tại là **`/student`**.

**2. Vì sao khi gọi `GET /students` lại bị lỗi 404 Not Found?**

Vì trong source code không có endpoint **`/students`**, chỉ có **`/student`** nên FastAPI không tìm thấy đường dẫn.

**3. Vì sao tên endpoint `/student` chưa phù hợp với yêu cầu lấy danh sách sinh viên?**

Vì API trả về danh sách nên endpoint nên dùng danh từ số nhiều là **`/students`**.

**4. Vì sao dòng `return students[0]` chưa đúng với yêu cầu nghiệp vụ?**

Vì chỉ trả về sinh viên đầu tiên, trong khi yêu cầu là trả về toàn bộ danh sách sinh viên.

**5. API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?**

Đường dẫn đúng là **`/students`**.

"""


from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_students():
    return students

