import os
import glob
import shutil
import tkinter
from tkinter import filedialog
print("[拡張子でファイル整理 Ver1.00]")
tk = tkinter.Tk()
tk.withdraw()
iDir = os.path.abspath(os.path.dirname(__file__))
titleText = "整理したいファイルがあるフォルダを選択"
dir = filedialog.askdirectory(title = titleText, initialdir = iDir)
if dir != "":
  print("ファイル整理を開始します。")
  print("...処理中...")
  files = glob.glob(os.path.join(dir, '*.*'), recursive = False)
  for file in files:
  
    #フォルダ名に.が混じったものが含まれる可能性があるので、ファイルかどうかを判定する
    if os.path.isfile(file):
  
      fileName, extention = os.path.splitext(file)    #ファイル名（パス含む）と拡張子に分解
      extention = extention.strip(".")                #.を消去
      childPath = dir + "/" +  extention                #子フォルダのパスを作成
      
      #子フォルダが存在していなければ作成
      if not os.path.isdir(childPath):
        os.mkdir(childPath)
      
      #移動
      shutil.move(file, childPath)
  print("ファイル整理が完了しました。")
  
else:
  print("キャンセルされました。何もせずに終了します。")
