import tkinter as tk
from compressmodules import compress, decompress
from tkinter import filedialog

def open_file():
    filename = filedialog.askopenfilename(initialdir='/Desktop', title = 'Select a file to compress')
    return filename

def compression(i,o):
    compress(i,o)


def decompression(i,o):
    decompress(i,o)


window = tk.Tk()

# input_label = tk.Label(window, text="File to be compressed").grid(row=0, column=0)
# input_entry = tk.Entry(window)
# input_entry.grid(row=0,column=1)

# output_label = tk.Label(window,text="File after compression").grid(row=1,column=0)
# output_entry = tk.Entry(window)
# output_entry.grid(row=1,column=1)

compress_button = tk.Button(window,text="Compress", command= lambda : compression(open_file(),"compressed_output.txt")).grid(row=2,column=0)
decompress_button = tk.Button(window, text="De-Compress", command= lambda : decompression(open_file(),"decompressed_output.txt")).grid(row=2,column=1)

window.title("Compress engine")
window.geometry("600x400")

window.mainloop()