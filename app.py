import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
from watermark_utils import add_logo_watermark, add_text_watermark, get_supported_formats, validate_image_file

class WatermarkApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Watermarking - Đồ án cơ sở 1")
        self.root.geometry("500x600")
        self.root.resizable(True, True)
        
        # Khởi tạo các biến lưu trữ dữ liệu của app
        self.input_image_path = tk.StringVar()
        self.logo_path = tk.StringVar()
        self.output_path = tk.StringVar()
        self.watermark_type = tk.StringVar(value="logo")
        self.watermark_text = tk.StringVar(value="© Your Name")
        self.logo_position = tk.StringVar(value="center")
        self.logo_scale = tk.IntVar(value=15)
        self.logo_opacity = tk.IntVar(value=255)
        self.text_font_size = tk.IntVar(value=80)
        self.text_opacity = tk.IntVar(value=80)
        
        # Thiết lập giao diện người dùng
        self.setup_ui()
        
    def setup_ui(self):
        # Tạo frame tiêu đề
        title_frame = ttk.Frame(self.root)
        title_frame.pack(pady=10)
        
        # Hiển thị tiêu đề ứng dụng
        ttk.Label(title_frame, text="IMAGE WATERMARKING", 
                 font=("Arial", 16, "bold")).pack()
        ttk.Label(title_frame, text="Đồ án cơ sở 1 - Ngành Công nghệ Phần mềm", 
                 font=("Arial", 10)).pack()
        
        # Tạo frame chính chứa các thành phần UI
        main_frame = ttk.Frame(self.root)
        main_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # Tạo các phần giao diện
        self.create_input_section(main_frame)
        self.create_type_section(main_frame)
        self.create_logo_section(main_frame)
        self.create_text_section(main_frame)
        self.create_buttons_section(main_frame)
        
        # Cập nhật giao diện theo loại watermark được chọn
        self.on_type_change()
        
    def create_input_section(self, parent):
        # Tạo khung chọn file ảnh gốc
        file_frame = ttk.LabelFrame(parent, text="Chọn ảnh gốc", padding="10")
        file_frame.pack(fill="x", pady=(0, 10))
        
        # Layout: Label + Entry + Button để chọn file
        ttk.Label(file_frame, text="Ảnh gốc:").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(file_frame, textvariable=self.input_image_path, width=40).grid(
            row=0, column=1, padx=(10, 5), pady=2)
        ttk.Button(file_frame, text="Chọn", command=self.select_input_image).grid(
            row=0, column=2, pady=2)
        
    def create_type_section(self, parent):
        # Tạo khung chọn loại watermark (logo hoặc text)
        type_frame = ttk.LabelFrame(parent, text="Loại watermark", padding="10")
        type_frame.pack(fill="x", pady=(0, 10))
        
        # Radio button để chọn loại watermark
        ttk.Radiobutton(type_frame, text="Logo Watermark", 
                       variable=self.watermark_type, value="logo", 
                       command=self.on_type_change).pack(anchor="w")
        ttk.Radiobutton(type_frame, text="Text Watermark", 
                       variable=self.watermark_type, value="text", 
                       command=self.on_type_change).pack(anchor="w")
        
    def create_logo_section(self, parent):
        # Tạo khung tùy chọn cho logo watermark
        self.logo_frame = ttk.LabelFrame(parent, text="Tùy chọn Logo", padding="10")
        
        # Chọn file logo
        ttk.Label(self.logo_frame, text="File logo:").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(self.logo_frame, textvariable=self.logo_path, width=35).grid(
            row=0, column=1, padx=(10, 5), pady=2)
        ttk.Button(self.logo_frame, text="Chọn", command=self.select_logo).grid(
            row=0, column=2, pady=2)
        
        # Chọn vị trí đặt logo
        ttk.Label(self.logo_frame, text="Vị trí:").grid(row=1, column=0, sticky="w", pady=2)
        position_combo = ttk.Combobox(self.logo_frame, textvariable=self.logo_position, 
                                     values=["center", "topleft", "topright", "bottomleft", "bottomright"], 
                                     state="readonly", width=15)
        position_combo.grid(row=1, column=1, sticky="w", padx=(10, 5), pady=2)
        
        # Điều chỉnh kích thước logo (phần trăm)
        ttk.Label(self.logo_frame, text="Kích thước (%):").grid(row=2, column=0, sticky="w", pady=2)
        scale_spin = ttk.Spinbox(self.logo_frame, from_=5, to=50, textvariable=self.logo_scale, width=10)
        scale_spin.grid(row=2, column=1, sticky="w", padx=(10, 5), pady=2)
        
        # Điều chỉnh độ trong suốt của logo
        ttk.Label(self.logo_frame, text="Độ trong suốt:").grid(row=3, column=0, sticky="w", pady=2)
        opacity_spin = ttk.Spinbox(self.logo_frame, from_=10, to=255, textvariable=self.logo_opacity, width=10)
        opacity_spin.grid(row=3, column=1, sticky="w", padx=(10, 5), pady=2)
        
    def create_text_section(self, parent):
        # Tạo khung tùy chọn cho text watermark
        self.text_frame = ttk.LabelFrame(parent, text="Tùy chọn Text", padding="10")
        
        # Nhập nội dung text watermark
        ttk.Label(self.text_frame, text="Nội dung:").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(self.text_frame, textvariable=self.watermark_text, width=35).grid(
            row=0, column=1, padx=(10, 5), pady=2)
        
        # Điều chỉnh kích thước font chữ
        ttk.Label(self.text_frame, text="Kích thước font:").grid(row=1, column=0, sticky="w", pady=2)
        font_spin = ttk.Spinbox(self.text_frame, from_=20, to=200, textvariable=self.text_font_size, width=10)
        font_spin.grid(row=1, column=1, sticky="w", padx=(10, 5), pady=2)
        
        # Điều chỉnh độ trong suốt của text
        ttk.Label(self.text_frame, text="Độ trong suốt:").grid(row=2, column=0, sticky="w", pady=2)
        opacity_spin = ttk.Spinbox(self.text_frame, from_=10, to=255, textvariable=self.text_opacity, width=10)
        opacity_spin.grid(row=2, column=1, sticky="w", padx=(10, 5), pady=2)
        
    def create_buttons_section(self, parent):
        # Tạo khung chứa các nút bấm
        button_frame = ttk.Frame(parent)
        button_frame.pack(fill="x", pady=10)
        
        # Các nút chức năng chính
        ttk.Button(button_frame, text="Thêm Watermark", 
                  command=self.add_watermark, style="Accent.TButton").pack(side="left", padx=(0, 10))
        ttk.Button(button_frame, text="Reset", 
                  command=self.reset_form).pack(side="left", padx=(0, 10))
        ttk.Button(button_frame, text="Thoát", 
                  command=self.root.quit).pack(side="right")
        
    def on_type_change(self):
        # Hiển thị/ẩn khung tùy chọn theo loại watermark được chọn
        if self.watermark_type.get() == "logo":
            self.logo_frame.pack(fill="x", pady=(0, 10))
            self.text_frame.pack_forget()
        else:
            self.text_frame.pack(fill="x", pady=(0, 10))
            self.logo_frame.pack_forget()
            
    def select_input_image(self):
        # Mở hộp thoại chọn file ảnh gốc
        file_path = filedialog.askopenfilename(
            title="Chọn ảnh gốc", 
            filetypes=get_supported_formats()
        )
        if file_path:
            self.input_image_path.set(file_path)
            # Tự động tạo đường dẫn file output
            self.generate_output_path(file_path)
            
    def select_logo(self):
        # Mở hộp thoại chọn file logo
        file_path = filedialog.askopenfilename(
            title="Chọn logo", 
            filetypes=get_supported_formats()
        )
        if file_path:
            # Kiểm tra tính hợp lệ của file logo
            if validate_image_file(file_path):
                self.logo_path.set(file_path)
            else:
                messagebox.showerror("Lỗi", "File logo không hợp lệ!")
                
    def generate_output_path(self, input_path):
        # Tự động tạo đường dẫn file kết quả dựa trên file gốc
        base_name = os.path.basename(os.path.splitext(input_path)[0])
        ext = os.path.splitext(input_path)[1]
        script_dir = os.path.dirname(os.path.abspath(__file__))
        output_dir = os.path.join(script_dir, "output")
        
        # Tạo thư mục output nếu chưa tồn tại
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
            
        # Tạo tên file với hậu tố "_watermarked"
        output_file = os.path.join(output_dir, f"{base_name}_watermarked{ext}")
        self.output_path.set(output_file)
        
    def add_watermark(self):
        # Kiểm tra file ảnh gốc có được chọn không
        if not self.input_image_path.get():
            messagebox.showerror("Lỗi", "Vui lòng chọn ảnh gốc!")
            return
            
        # Kiểm tra file ảnh gốc có tồn tại không
        if not os.path.exists(self.input_image_path.get()):
            messagebox.showerror("Lỗi", "File ảnh gốc không tồn tại!")
            return
            
        # Tạo thư mục output nếu cần thiết
        output_dir = os.path.dirname(self.output_path.get())
        if output_dir and not os.path.exists(output_dir):
            try:
                os.makedirs(output_dir)
            except Exception as e:
                messagebox.showerror("Lỗi", f"Không thể tạo thư mục output: {e}")
                return
                
        try:
            success = False
            
            # Xử lý logo watermark
            if self.watermark_type.get() == "logo":
                # Kiểm tra file logo được chọn
                if not self.logo_path.get():
                    messagebox.showerror("Lỗi", "Vui lòng chọn file logo!")
                    return
                if not os.path.exists(self.logo_path.get()):
                    messagebox.showerror("Lỗi", "File logo không tồn tại!")
                    return
                # Gọi hàm thêm logo watermark với các tham số đã chọn
                success = add_logo_watermark(
                    self.input_image_path.get(),
                    self.logo_path.get(),
                    self.output_path.get(),
                    self.logo_position.get(),
                    self.logo_scale.get(),
                    self.logo_opacity.get()
                )
            else:
                # Xử lý text watermark
                # Kiểm tra nội dung text được nhập
                if not self.watermark_text.get().strip():
                    messagebox.showerror("Lỗi", "Vui lòng nhập nội dung text!")
                    return
                # Gọi hàm thêm text watermark với các tham số đã chọn       
                success = add_text_watermark(
                    self.input_image_path.get(),
                    self.watermark_text.get(),
                    self.output_path.get(),
                    self.text_font_size.get(),
                    self.text_opacity.get()
                )
                
            # Hiển thị kết quả
            if success:
                messagebox.showinfo("Thành công", 
                                  f"Đã thêm watermark thành công!\nFile được lưu tại: {self.output_path.get()}")
            else:
                messagebox.showerror("Lỗi", "Không thể thêm watermark! Vui lòng kiểm tra console để xem chi tiết.")
                
        except Exception as e:
            # Xử lý lỗi nếu có vấn đề xảy ra
            messagebox.showerror("Lỗi", f"Lỗi: {str(e)}")
            
    def reset_form(self):
        # Đặt lại tất cả các giá trị về mặc định
        self.input_image_path.set("")
        self.logo_path.set("")
        self.output_path.set("")
        self.watermark_text.set("© Your Name")
        self.logo_position.set("center")
        self.logo_scale.set(15)
        self.logo_opacity.set(255)
        self.text_font_size.set(80)
        self.text_opacity.set(80)
        self.watermark_type.set("logo")
        # Cập nhật giao diện
        self.on_type_change()

def main():
    # Khởi tạo cửa sổ chính của ứng dụng
    root = tk.Tk()
    
    # Tạo đối tượng ứng dụng
    app = WatermarkApp(root)
    
    # Đặt cửa sổ ở giữa màn hình
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    # Chạy vòng lặp chính của ứng dụng
    root.mainloop()

# Chạy ứng dụng khi file được thực thi trực tiếp
if __name__ == "__main__":
    main() 