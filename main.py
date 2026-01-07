import pygame as pg
import sys

pg.display.set_caption("タイトル")
screen = pg.display.set_mode((800, 600))  #ゲーム画面のサイズ

def main():
    pg.display.update()  #画面の更新

if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()