from unidecode import unidecode
import re

def chuyen_doi_chuoi(chuoi):
    # Chuyển đổi các ký tự sang chữ thường và loại bỏ ký tự có dấu
    chuoi = unidecode(chuoi.lower())
    
    # Loại bỏ các ký tự không mong muốn và thay thế bằng dấu gạch ngang
    chuoi = re.sub(r'[^a-z0-9]+', '-', chuoi)
    
    # Loại bỏ dấu gạch ngang ở đầu và cuối chuỗi nếu có
    chuoi = chuoi.strip('-')
    
    return chuoi

chuoi_ban_dau = "Tiếng Trung giao tiếp - Cao cấp 1 (Phần 2)"
chuoi_da_chuyen_doi = chuyen_doi_chuoi(chuoi_ban_dau)
print(chuoi_da_chuyen_doi)  # Kết quả: "tieng-trung-giao-tiep-cao-cap-1-phan-2"
