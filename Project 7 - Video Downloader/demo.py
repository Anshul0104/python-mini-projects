from tkinter import *
from tkinter import filedialog
import yt_dlp


def download():
    video_path = url_entry.get()
    dir_path = path_label.cget("text")

    ydl_opts = {
        'outtmpl': f'{dir_path}/%(title)s_%(format_id)s.%(ext)s',
        'format': 'bestvideo,bestaudio',
        'noplaylist': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([video_path])
    

def get_path():
    path = filedialog.askdirectory()
    path_label.config(text=path)

root = Tk()

root.title("Video Downloader")
canvas = Canvas(root, width=400, height=300)
canvas.pack()

app_label = Label(root, text="Video Downloader", fg='blue', font=('Arial',20))
canvas.create_window(200,20,window=app_label)

url_label = Label(root, text="Enter video url")
url_entry = Entry(root)
canvas.create_window(200,80,window=url_label)
canvas.create_window(200,100,window=url_entry)

path_label = Label(root, text="Select path to download")
path_button = Button(root, text="Select",command=get_path)
canvas.create_window(200,150,window=path_label)
canvas.create_window(200, 180, window=path_button)

download_button = Button(root, text="Download",command=download)
canvas.create_window(200, 250, window=download_button)

root.mainloop()