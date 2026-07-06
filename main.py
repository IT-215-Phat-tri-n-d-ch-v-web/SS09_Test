from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from typing import Optional, Any
from datetime import datetime, timezone

app = FastAPI(title="Elearning course API")

courses_db = [
    {"id": 1, "course_name": "FastAPI Masterclass", "duration_hours": 32, "price": 1500000, "status": "active", "created_at": "2026-07-01T02:00:00Z"},
    {"id": 2, "course_name": "NextJS Next-Level", "duration_hours": 45, "price": 1800000, "status": "active", "created_at": "2026-07-01T03:15:00Z"}
]

class CousreCreate(BaseModel):
    course_name : str = Field(..., min_lenght= 5, description="Tên khóa học")
    duration_hours: int = Field(..., gt= 0, description="Số giờ học của khóa")
    price: int = Field(..., ge= 0, description="Giá tiền khóa học")

def create_standard_response(status_code: int, message: str, data: Any, error: Optional[str], path: str):
    return {
        "statusCode": status_code,
        "message": message,
        "data": data,
        "error": error,
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "path": path
    }

@app.get("/courses")
async def get_courses(request: Request):
    return JSONResponse(
        status_code=200,
        content=create_standard_response(
            status_code=200,
            message="Lấy danh sách khóa học thành công!",
            data=courses_db,
            error=None,
            path=request.url.path
        )
    )


@app.post("/courses")
async def create_courses(course: CousreCreate, request: Request):
    for c in courses_db:
        if c.get("course_name") == course.course_name:
            return JSONResponse(
                status_code=400,
                content = create_standard_response(
                    status_code=400,
                    message="Lỗi: Tên khóa học này đã tồn tại!!!",
                    data= None,
                    error= "ERR-EDU-01: Course name duplicates an existing record in memory array.",
                    path= request.url.path
                )
                
            )


@app.delete("/courses/{course_id}")
async def delete_course(course_id: int, request: Request):
    for i, c in enumerate(courses_db):
        if c.get("id") == course_id:
            del courses_db[i]
            return JSONResponse(
                status_code=200,
                content=create_standard_response(
                    status_code=200,
                    message="Xóa khóa học thành công!",
                    data=None,
                    error=None,
                    path=request.url.path
                )
            )

    return JSONResponse(
        status_code=404,
        content=create_standard_response(
            status_code=404,
            message="Lỗi: Không tìm thấy mã khóa học yêu cầu để xóa!",
            data=None,
            error="ERR-EDU-02: Target course ID can not be found.",
            path=request.url.path
        )
    )