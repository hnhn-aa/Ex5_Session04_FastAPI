import random
from typing import Optional
from fastapi import FastAPI, status
from pydantic import BaseModel, EmailStr, Field, field_validator

app = FastAPI(title="Hệ thống Đăng ký Học viên Sáng tạo")

# ----------------------------------------------------
# ĐỊNH NGHĨA REQUEST BODY SCHEMA (PYDANTIC)
# ----------------------------------------------------
class StudentRegisterRequest(BaseModel):
    # Quy tắc 1: Không trống, tối thiểu 3 ký tự
    full_name: str = Field(..., min_length=3, description="Họ và tên học viên")
    
    # Quy tắc 2: Đúng định dạng email
    email: EmailStr = Field(..., description="Email liên hệ")
    
    # Quy tắc 3: Tuổi từ 15 đến 60
    age: int = Field(..., ge=15, le=60, description="Tuổi từ 15 đến 60")
    
    # Quy tắc 4 & 5: Chỉ chứa số, độ dài từ 10 đến 11 ký tự
    phone: str = Field(
        ..., 
        min_length=10, 
        max_length=11, 
        pattern=r"^\d+$", 
        description="Số điện thoại chỉ gồm các chữ số, từ 10-11 số"
    )
    
    course: str = Field(..., description="Khóa học đăng ký")
    
    # Quy tắc 6: Không bắt buộc, tối đa 200 ký tự
    note: Optional[str] = Field(None, max_length=200, description="Ghi chú thêm (tối đa 200 ký tự)")

    # --- TÍNH NĂNG SÁNG TẠO 1: CHUẨN HÓA DỮ LIỆU ---
    @field_validator("full_name")
    @classmethod
    def clean_name(cls, v: str) -> str:
        # Loại bỏ khoảng trắng thừa và viết hoa chữ cái đầu mỗi từ
        words = v.strip().split()
        return " ".join(word.capitalize() for word in words)

    @field_validator("email")
    @classmethod
    def clean_email(cls, v: str) -> str:
        # Chuyển email về dạng chữ thường
        return v.strip().lower()


# ----------------------------------------------------
# API ENDPOINT
# ----------------------------------------------------
@app.post("/students/register", status_code=status.HTTP_201_CREATED)
def register_student(student: StudentRegisterRequest):
    
    # --- TÍNH NĂNG SÁNG TẠO 2: TỰ SINH MÃ ĐĂNG KÝ HỌC VIÊN ---
    random_id = random.randint(1000, 9999)
    student_code = f"STU-2026-{random_id}"
    
    # Chuẩn bị dữ liệu trả về theo đúng format yêu cầu
    response_data = {
        "student_code": student_code,  # Mã học viên sáng tạo thêm
        "full_name": student.full_name,
        "email": student.email,
        "age": student.age,
        "phone": student.phone,
        "course": student.course,
        "note": student.note
    }
    
    return {
        "message": "Đăng ký học viên thành công",
        "data": response_data
    }