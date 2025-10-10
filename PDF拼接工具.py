import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PyPDF2 import PdfReader, PdfWriter
import os


class PDFMerger:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF拼接工具")
        self.root.geometry("600x450")

        # 变量
        self.file1_path = tk.StringVar()
        self.file2_path = tk.StringVar()
        self.output_name = tk.StringVar(value="merged_output.pdf")

        self.create_widgets()

    def create_widgets(self):
        # 文件选择区域
        file_frame = ttk.LabelFrame(self.root, text="选择PDF文件", padding=10)
        file_frame.pack(fill="x", padx=10, pady=5)

        # 第一个文件
        ttk.Label(file_frame, text="第一个PDF:").grid(row=0, column=0, sticky="w", pady=5)
        ttk.Entry(file_frame, textvariable=self.file1_path, width=50).grid(row=0, column=1, padx=5, pady=5)
        ttk.Button(file_frame, text="浏览", command=lambda: self.browse_file(self.file1_path)).grid(row=0, column=2,
                                                                                                    padx=5, pady=5)

        # 第二个文件
        ttk.Label(file_frame, text="第二个PDF:").grid(row=1, column=0, sticky="w", pady=5)
        ttk.Entry(file_frame, textvariable=self.file2_path, width=50).grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(file_frame, text="浏览", command=lambda: self.browse_file(self.file2_path)).grid(row=1, column=2,
                                                                                                    padx=5, pady=5)

        # 输出设置区域
        output_frame = ttk.LabelFrame(self.root, text="输出设置", padding=10)
        output_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(output_frame, text="输出文件名:").grid(row=0, column=0, sticky="w", pady=5)
        ttk.Entry(output_frame, textvariable=self.output_name, width=40).grid(row=0, column=1, padx=5, pady=5,
                                                                              sticky="w")

        # 操作按钮区域
        button_frame = ttk.Frame(self.root)
        button_frame.pack(fill="x", padx=10, pady=20)

        ttk.Button(button_frame, text="拼接PDF", command=self.merge_pdfs).pack(side="left", padx=(0, 10))
        ttk.Button(button_frame, text="清空选择", command=self.clear_selection).pack(side="left", padx=(0, 10))
        ttk.Button(button_frame, text="退出", command=self.root.quit).pack(side="left")

        # 信息显示区域
        info_frame = ttk.LabelFrame(self.root, text="操作说明", padding=10)
        info_frame.pack(fill="both", expand=True, padx=10, pady=5)

        info_text = """
1. 点击"浏览"按钮选择要拼接的两个PDF文件
2. 可以修改输出文件名（默认为merged_output.pdf）
3. 点击"拼接PDF"按钮执行拼接操作
4. 拼接后的文件将保存在原第一个文件同目录下

注意：
- 请确保已安装PyPDF2库，可通过命令"pip install PyPDF2"安装
- 拼接顺序为：第一个文件在前，第二个文件在后
- 如果输出文件名已存在，将会被覆盖
        """

        ttk.Label(info_frame, text=info_text, justify="left").pack(anchor="w")

    def browse_file(self, file_var):
        filename = filedialog.askopenfilename(
            title="选择PDF文件",
            filetypes=[("PDF文件", "*.pdf"), ("所有文件", "*.*")]
        )
        if filename:
            file_var.set(filename)

    def clear_selection(self):
        self.file1_path.set("")
        self.file2_path.set("")
        self.output_name.set("merged_output.pdf")

    def merge_pdfs(self):
        if not self.file1_path.get() or not self.file2_path.get():
            messagebox.showerror("错误", "请选择两个PDF文件")
            return

        if not self.output_name.get():
            messagebox.showerror("错误", "请输入输出文件名")
            return

        # 确保输出文件名以.pdf结尾
        output_filename = self.output_name.get()
        if not output_filename.lower().endswith('.pdf'):
            output_filename += '.pdf'

        try:
            # 确定输出路径
            input_dir = os.path.dirname(self.file1_path.get())
            output_path = os.path.join(input_dir, output_filename)

            # 创建PDF写入器
            writer = PdfWriter()

            # 添加第一个PDF的所有页面
            reader1 = PdfReader(self.file1_path.get())
            for page in reader1.pages:
                writer.add_page(page)

            # 添加第二个PDF的所有页面
            reader2 = PdfReader(self.file2_path.get())
            for page in reader2.pages:
                writer.add_page(page)

            # 保存拼接后的PDF
            with open(output_path, "wb") as output_file:
                writer.write(output_file)

            messagebox.showinfo("成功", f"PDF拼接完成！\n保存为: {output_path}")

        except Exception as e:
            messagebox.showerror("错误", f"处理PDF时发生错误:\n{str(e)}")


if __name__ == "__main__":
    root = tk.Tk()
    app = PDFMerger(root)
    root.mainloop()