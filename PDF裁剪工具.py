import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PyPDF2 import PdfReader, PdfWriter
import os


class PDFCropper:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF页面裁剪工具")
        self.root.geometry("500x400")

        # 变量
        self.file_path = tk.StringVar()
        self.start_page = tk.StringVar()
        self.end_page = tk.StringVar()

        self.create_widgets()

    def create_widgets(self):
        # 文件选择区域
        file_frame = ttk.LabelFrame(self.root, text="选择PDF文件", padding=10)
        file_frame.pack(fill="x", padx=10, pady=5)

        ttk.Entry(file_frame, textvariable=self.file_path, width=50).pack(side="left", fill="x", expand=True)
        ttk.Button(file_frame, text="浏览", command=self.browse_file).pack(side="right", padx=(5, 0))

        # 页面选择区域
        page_frame = ttk.LabelFrame(self.root, text="选择页面范围", padding=10)
        page_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(page_frame, text="起始页:").grid(row=0, column=0, sticky="w")
        ttk.Entry(page_frame, textvariable=self.start_page, width=10).grid(row=0, column=1, sticky="w", padx=(5, 20))

        ttk.Label(page_frame, text="结束页:").grid(row=0, column=2, sticky="w")
        ttk.Entry(page_frame, textvariable=self.end_page, width=10).grid(row=0, column=3, sticky="w", padx=(5, 0))

        # 操作按钮区域
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", padx=10, pady=20)

        ttk.Button(button_frame, text="裁剪PDF", command=self.crop_pdf).pack(side="left", padx=(0, 10))
        ttk.Button(button_frame, text="退出", command=self.root.quit).pack(side="left")

        # 信息显示区域
        info_frame = ttk.LabelFrame(self.root, text="操作说明", padding=10)
        info_frame.pack(fill="both", expand=True, padx=10, pady=5)

        info_text = """
1. 点击"浏览"按钮选择要裁剪的PDF文件
2. 输入起始页和结束页的页码
   - 页码从1开始计数
   - 例如：要裁剪第3页到第7页，起始页填3，结束页填7
3. 点击"裁剪PDF"按钮执行裁剪操作
4. 裁剪后的文件将保存在原文件同目录下，文件名添加"_cropped"后缀

注意：请确保已安装PyPDF2库，可通过命令"pip install PyPDF2"安装
        """

        ttk.Label(info_frame, text=info_text, justify="left").pack(anchor="w")

    def browse_file(self):
        filename = filedialog.askopenfilename(
            title="选择PDF文件",
            filetypes=[("PDF文件", "*.pdf"), ("所有文件", "*.*")]
        )
        if filename:
            self.file_path.set(filename)

    def crop_pdf(self):
        if not self.file_path.get():
            messagebox.showerror("错误", "请先选择PDF文件")
            return

        try:
            start = int(self.start_page.get()) - 1  # 转换为0基索引
            end = int(self.end_page.get()) - 1
        except ValueError:
            messagebox.showerror("错误", "请输入有效的页码数字")
            return

        if start < 0 or end < start:
            messagebox.showerror("错误", "页码范围无效")
            return

        try:
            # 读取PDF文件
            reader = PdfReader(self.file_path.get())

            # 检查页码是否超出范围
            if end >= len(reader.pages):
                messagebox.showerror("错误", f"结束页超出文件总页数({len(reader.pages)})")
                return

            # 创建PDF写入器
            writer = PdfWriter()

            # 添加指定页面范围
            for page_num in range(start, end + 1):
                writer.add_page(reader.pages[page_num])

            # 生成输出文件名
            input_path = self.file_path.get()
            base_name = os.path.splitext(input_path)[0]
            output_path = f"{base_name}_cropped.pdf"

            # 保存裁剪后的PDF
            with open(output_path, "wb") as output_file:
                writer.write(output_file)

            messagebox.showinfo("成功", f"PDF裁剪完成！\n保存为: {output_path}")

        except Exception as e:
            messagebox.showerror("错误", f"处理PDF时发生错误:\n{str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFCropper(root)
    root.mainloop()