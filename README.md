Web Scraping Data Structure

Dữ liệu được thu thập bằng Scrapy từ các website: TopDev, FPT Jobs, edX, Edumall, VnExpress, Coursera.
Mỗi nguồn có cấu trúc dữ liệu riêng, được chuẩn hóa dưới dạng JSON.

1. TopDev (Việc làm IT)
{
  "Link": "string (URL chi tiết công việc)",
  "JobTitle": "string (Tên công việc)",
  "CompanyName": "string (Tên công ty)",
  "Address": "string (Địa chỉ làm việc)",
  "Description": ["array (Mô tả công việc)"],
  "Requirement": ["array (Yêu cầu ứng viên)"],
  "Benefit": ["array (Quyền lợi)"]
}


2. FPT Jobs (Tuyển dụng đa ngành)
{
  "Link": "string (URL chi tiết công việc)",
  "Vị trí tuyển dụng": "string",
  "Số lượng": "string",
  "Loại hình": "string (Toàn thời gian / Bán thời gian ...)",
  "Đơn vị": "string (Tên công ty / đơn vị)",
  "Mức lương": "string",
  "Hạn nộp hồ sơ": "string (dd-mm-yyyy)",
  "Chi tiết công việc": ["array (Danh sách mô tả công việc)"],
  "Yêu cầu công việc": ["array (Danh sách yêu cầu)"],
  "Quyền lợi": ["array (Danh sách quyền lợi)"],
  "Thông tin liên hệ": {
    "Tên": "string",
    "Email": "string",
    "Điện thoại": "string"
  }
}


3. edX (Khóa học online quốc tế)
{
  "link": "string (URL khóa học)",
  "title": "string (Tên khóa học)",
  "school": "string (Trường/đơn vị tổ chức)",
  "about": ["array (Giới thiệu khóa học)"],
  "will_learn": ["array (Các kiến thức/kỹ năng học được)"],
  "teacher": "string (Tên giảng viên)",
  "price": "string (Giá khóa học, nếu có)"
}

4. Edumall (Khóa học online Việt Nam)
{
  "Category_URL": "string (URL danh mục)",
  "Category": "string (Tên danh mục, ví dụ: Ngoại Ngữ)",
  "Course": [
    {
      "Link": "string (URL khóa học)",
      "Title": "string (Tên khóa học)",
      "Introduction": "string (Mô tả khóa học)",
      "Teacher": "string (Giảng viên)",
      "Price_root": "number (Giá gốc)",
      "Price_sale": "number (Giá khuyến mãi)"
    }
  ]
}


5. VnExpress (Báo điện tử)
{
  "Link": "string (URL bài báo)",
  "Title": "string (Tiêu đề bài viết)",
  "Description": "string (Mô tả ngắn)",
  "Content": "string (Nội dung chi tiết bài báo)"
}


6. Coursera (Khóa học online quốc tế)
{
  "course_title": "string (Tên khóa học/chuỗi chuyên ngành)",
  "course_learned": ["array (Kiến thức học được)"],
  "course_links": "string (URL khóa học)",
  "course_skill_gains": ["array (Kỹ năng đạt được)"]
}


🗂️ Mục đích sử dụng

Dữ liệu có thể dùng để phân tích thị trường việc làm, so sánh yêu cầu tuyển dụng giữa các nền tảng.

Phục vụ cho hệ thống gợi ý nghề nghiệp hoặc phân tích xu hướng học tập trực tuyến.

Dùng để huấn luyện mô hình NLP trong lĩnh vực tuyển dụng và giáo dục.
