#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
军棋对子玩法协助脚本
功能：作为裁判协助两名玩家进行军棋对战
"""

import tkinter as tk
from tkinter import messagebox
import time

class JunqiAssistant:
    def __init__(self):
        """初始化军棋协助系统"""
        # 棋子大小关系字典，值越大，棋子越大
        self.piece_values = {
            '工兵': 1,
            '排长': 2,
            '连长': 3,
            '营长': 4,
            '团长': 5,
            '旅长': 6,
            '师长': 7,
            '军长': 8,
            '司令': 9,
            '炸弹': 10,  # 炸弹特殊处理
            '地雷': 11,  # 地雷特殊处理
            '军旗': 0   # 军旗特殊处理
        }
        
        # 游戏状态
        self.game_state = {
            'player1': {'name': '玩家1', 'pieces': {}, 'mines_cleared': 0, 'flag_captured': False},
            'player2': {'name': '玩家2', 'pieces': {}, 'mines_cleared': 0, 'flag_captured': False},
            'current_turn': 'player1',
            'game_over': False,
            'winner': None
        }
        
        # 玩家输入的棋子
        self.player1_piece = ""
        self.player2_piece = ""
        
        # 创建GUI窗口
        self.create_gui()
        
        # 初始化游戏
        self.initialize_game()
    
    def create_gui(self):
        """创建GUI窗口"""
        # 创建主窗口
        self.root = tk.Tk()
        self.root.title("军棋对子玩法协助")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        
        # 设置背景色
        self.root.configure(bg="#f0f0f0")
        
        # 创建标题标签
        self.title_label = tk.Label(self.root, text="军棋对子玩法协助", font=("微软雅黑", 20, "bold"), bg="#f0f0f0")
        self.title_label.pack(pady=20)
        
        # 创建信息显示区域
        self.info_text = tk.Text(self.root, width=90, height=15, font=("微软雅黑", 12), state="disabled", wrap="word")
        self.info_text.pack(pady=10)
        
        # 创建按钮区域
        self.button_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.button_frame.pack(pady=20)
        
        self.start_battle_button = tk.Button(self.button_frame, text="开始对战", font=("微软雅黑", 14), width=15, height=2, command=self.start_battle)
        self.start_battle_button.pack(side="left", padx=15)
        
        self.help_button = tk.Button(self.button_frame, text="帮助", font=("微软雅黑", 14), width=15, height=2, command=self.show_help)
        self.help_button.pack(side="left", padx=15)
        
        self.reset_button = tk.Button(self.button_frame, text="重置游戏", font=("微软雅黑", 14), width=15, height=2, command=self.reset_game)
        self.reset_button.pack(side="left", padx=15)
        
        self.exit_button = tk.Button(self.button_frame, text="退出", font=("微软雅黑", 14), width=15, height=2, command=self.exit_game)
        self.exit_button.pack(side="left", padx=15)
        
        # 创建玩家输入窗口
        self.player_window = None
        self.player_input_entry = None
        self.player_input_label = None
        
    def initialize_game(self):
        """初始化游戏状态"""
        # 清空信息区域
        self.info_text.config(state="normal")
        self.info_text.delete(1.0, tk.END)
        
        # 显示游戏规则
        self.info_text.insert(tk.END, "=== 军棋对子玩法协助脚本 ===\n\n")
        self.info_text.insert(tk.END, "游戏规则：\n")
        self.info_text.insert(tk.END, "1. 棋子大小：司令 > 军长 > 师长 > 旅长 > 团长 > 营长 > 连长 > 排长 > 工兵\n")
        self.info_text.insert(tk.END, "2. 炸弹可以炸任何棋子，包括司令，炸弹和被炸棋子同时消失\n")
        self.info_text.insert(tk.END, "3. 地雷只能被工兵排除，其他棋子碰到地雷会被消灭\n")
        self.info_text.insert(tk.END, "4. 胜利条件：挖完对方的地雷后，将对方的军旗扛回本方大本营\n\n")
        self.info_text.insert(tk.END, "请两名玩家准备好，游戏即将开始...\n\n")
        self.info_text.config(state="disabled")
        
        # 获取玩家姓名
        self.get_player_names()
        
    def get_player_names(self):
        """获取玩家姓名"""
        # 创建姓名输入窗口
        name_window = tk.Toplevel(self.root)
        name_window.title("输入玩家姓名")
        name_window.geometry("400x200")
        name_window.resizable(False, False)
        name_window.transient(self.root)
        name_window.grab_set()
        
        # 玩家1姓名输入
        tk.Label(name_window, text="玩家1姓名：", font=("微软雅黑", 12)).pack(pady=10)
        player1_entry = tk.Entry(name_window, width=30, font=("微软雅黑", 12))
        player1_entry.pack(pady=5)
        
        # 玩家2姓名输入
        tk.Label(name_window, text="玩家2姓名：", font=("微软雅黑", 12)).pack(pady=10)
        player2_entry = tk.Entry(name_window, width=30, font=("微软雅黑", 12))
        player2_entry.pack(pady=5)
        
        def confirm_names():
            """确认玩家姓名"""
            player1_name = player1_entry.get().strip()
            player2_name = player2_entry.get().strip()
            
            if player1_name:
                self.game_state['player1']['name'] = player1_name
            if player2_name:
                self.game_state['player2']['name'] = player2_name
            
            name_window.destroy()
            
            # 显示游戏开始信息
            self.info_text.config(state="normal")
            self.info_text.insert(tk.END, f"游戏开始！{self.game_state['player1']['name']} vs {self.game_state['player2']['name']}\n\n")
            self.info_text.insert(tk.END, "请点击下方按钮进行操作\n")
            self.info_text.insert(tk.END, "开始对战 - 开始新的对战回合\n")
            self.info_text.insert(tk.END, "帮助 - 查看帮助信息\n")
            self.info_text.insert(tk.END, "重置游戏 - 重新开始游戏\n")
            self.info_text.insert(tk.END, "退出 - 退出游戏\n")
            self.info_text.config(state="disabled")
        
        # 创建确认按钮
        confirm_button = tk.Button(name_window, text="确认", font=("微软雅黑", 12), width=15, command=confirm_names)
        confirm_button.pack(pady=10)
    
    def get_piece_value(self, piece):
        """获取棋子的价值"""
        return self.piece_values.get(piece, 0)
    
    def compare_pieces(self, piece1, piece2):
        """比较两个棋子的大小，返回结果
        返回值：
        1: piece1 胜
        0: 平局（同归于尽）
        -1: piece2 胜
        """
        # 特殊情况处理
        if piece1 == '炸弹' or piece2 == '炸弹':
            return 0  # 炸弹同归于尽
        
        if piece1 == '地雷':
            if piece2 == '工兵':
                return -1  # 工兵排地雷
            else:
                return 0  # 其他棋子碰地雷同归于尽
        
        if piece2 == '地雷':
            if piece1 == '工兵':
                return 1  # 工兵排地雷
            else:
                return 0  # 其他棋子碰地雷同归于尽
        
        # 军旗特殊处理
        if piece1 == '军旗':
            return -1
        if piece2 == '军旗':
            return 1
        
        # 普通棋子比较
        value1 = self.get_piece_value(piece1)
        value2 = self.get_piece_value(piece2)
        
        if value1 > value2:
            return 1
        elif value1 == value2:
            return 0
        else:
            return -1
    
    def check_win_condition(self):
        """检查胜利条件"""
        # 检查军旗是否被扛走
        if self.game_state['player1']['flag_captured']:
            self.game_state['game_over'] = True
            self.game_state['winner'] = 'player1'
            return True
        if self.game_state['player2']['flag_captured']:
            self.game_state['game_over'] = True
            self.game_state['winner'] = 'player2'
            return True
        return False
    
    def start_battle(self):
        """开始战斗"""
        # 清空信息区域
        self.info_text.config(state="normal")
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(tk.END, "=== 军棋对战回合 ===\n\n")
        self.info_text.config(state="disabled")
        
        # 重置玩家输入
        self.player1_piece = ""
        self.player2_piece = ""
        
        # 玩家1输入
        self.get_player_piece(1)
    
    def get_player_piece(self, player_num):
        """获取玩家棋子"""
        # 创建玩家输入窗口
        self.player_window = tk.Toplevel(self.root)
        self.player_window.title(f"{self.game_state[f'player{player_num}']['name']} 选择棋子")
        self.player_window.geometry("400x450")
        self.player_window.resizable(False, False)
        self.player_window.transient(self.root)
        self.player_window.grab_set()
        
        # 设置窗口位置
        self.player_window.geometry("+" + str(self.root.winfo_x() + 50) + "+" + str(self.root.winfo_y() + 50))
        
        # 创建提示标签
        if player_num == 1:
            prompt = f"请 {self.game_state['player1']['name']} 选择棋子："
        else:
            prompt = f"请 {self.game_state['player2']['name']} 选择棋子："
        
        self.player_input_label = tk.Label(self.player_window, text=prompt, font=("微软雅黑", 12))
        self.player_input_label.pack(pady=15)
        
        # 创建提示信息
        hint_label = tk.Label(self.player_window, text="（选择后请转身，让对方看不到）", font=('微软雅黑', 10), fg="gray")
        hint_label.pack(pady=5)
        
        # 创建棋子选择区域
        piece_frame = tk.Frame(self.player_window)
        piece_frame.pack(pady=10)
        
        # 棋子列表
        pieces = ['工兵', '排长', '连长', '营长', '团长', '旅长', '师长', '军长', '司令', '炸弹', '地雷', '军旗']
        
        # 创建棋子按钮
        row = 0
        col = 0
        for piece in pieces:
            piece_button = tk.Button(piece_frame, text=piece, font=("微软雅黑", 10), width=8, height=2,
                                   command=lambda p=piece: self.select_piece(p, player_num))
            piece_button.grid(row=row, column=col, padx=5, pady=5)
            col += 1
            if col >= 3:
                col = 0
                row += 1
    
    def select_piece(self, piece, player_num):
        """选择棋子"""
        # 保存玩家输入
        if player_num == 1:
            self.player1_piece = piece
        else:
            self.player2_piece = piece
        
        # 关闭输入窗口
        self.player_window.destroy()
        
        # 显示地雷信息
        self.info_text.config(state="normal")
        if piece == '地雷':
            if player_num == 1:
                self.info_text.insert(tk.END, f"{self.game_state['player1']['name']} 出的是：地雷\n")
            else:
                self.info_text.insert(tk.END, f"{self.game_state['player2']['name']} 出的是：地雷\n")
        else:
            if player_num == 1:
                self.info_text.insert(tk.END, f"{self.game_state['player1']['name']} 已输入棋子\n")
            else:
                self.info_text.insert(tk.END, f"{self.game_state['player2']['name']} 已输入棋子\n")
        self.info_text.config(state="disabled")
        
        # 延迟一秒，让玩家有时间转身
        self.root.after(1000, lambda p=player_num: self.next_step(p))
    
    def confirm_piece(self, player_num):
        """确认玩家棋子"""
        piece = self.player_input_entry.get().strip()
        
        # 验证棋子名称
        if piece not in self.piece_values:
            messagebox.showerror("错误", "输入的棋子名称不正确，请重新输入")
            return
        
        # 保存玩家输入
        if player_num == 1:
            self.player1_piece = piece
        else:
            self.player2_piece = piece
        
        # 关闭输入窗口
        self.player_window.destroy()
        
        # 显示地雷信息
        self.info_text.config(state="normal")
        if piece == '地雷':
            if player_num == 1:
                self.info_text.insert(tk.END, f"{self.game_state['player1']['name']} 出的是：地雷\n")
            else:
                self.info_text.insert(tk.END, f"{self.game_state['player2']['name']} 出的是：地雷\n")
        else:
            if player_num == 1:
                self.info_text.insert(tk.END, f"{self.game_state['player1']['name']} 已输入棋子\n")
            else:
                self.info_text.insert(tk.END, f"{self.game_state['player2']['name']} 已输入棋子\n")
        self.info_text.config(state="disabled")
        
        # 延迟一秒，让玩家有时间转身
        self.root.after(1000, lambda p=player_num: self.next_step(p))
    
    def next_step(self, player_num):
        """下一步操作"""
        # 如果是玩家1输入，等待玩家2输入
        if player_num == 1:
            # 清空信息区域，防止玩家2看到
            self.info_text.config(state="normal")
            self.info_text.delete(1.0, tk.END)
            self.info_text.insert(tk.END, "=== 军棋对战回合 ===\n\n")
            self.info_text.config(state="disabled")
            
            # 玩家2输入
            self.get_player_piece(2)
        else:
            # 双方都已输入，处理战斗
            self.process_battle()
    
    def process_battle(self):
        """处理战斗结果"""
        # 比较棋子
        result = self.compare_pieces(self.player1_piece, self.player2_piece)
        
        # 判定胜利
        if result == 1:
            winner = 'player1'
            winner_name = self.game_state['player1']['name']
        elif result == -1:
            winner = 'player2'
            winner_name = self.game_state['player2']['name']
        else:
            winner = None
            winner_name = None
        
        # 显示战斗结果
        self.info_text.config(state="normal")
        self.info_text.insert(tk.END, "=== 战斗结果 ===\n")
        if winner_name:
            self.info_text.insert(tk.END, f"胜利者：{winner_name}！\n")
        else:
            self.info_text.insert(tk.END, "双方同归于尽！\n")
        self.info_text.config(state="disabled")
        
        # 检查是否有军旗被扛走
        if self.player1_piece == '军旗' or self.player2_piece == '军旗':
            if winner == 'player1':
                self.game_state['player1']['flag_captured'] = True
                self.game_state['game_over'] = True
                self.game_state['winner'] = 'player1'
            elif winner == 'player2':
                self.game_state['player2']['flag_captured'] = True
                self.game_state['game_over'] = True
                self.game_state['winner'] = 'player2'
        
        # 检查胜利条件
        if self.game_state['game_over']:
            final_winner_name = self.game_state[self.game_state['winner']]['name']
            self.info_text.config(state="normal")
            self.info_text.insert(tk.END, "\n=== 游戏结束 ===\n")
            self.info_text.insert(tk.END, f"最终胜利者：{final_winner_name}！\n")
            self.info_text.config(state="disabled")
        else:
            # 继续游戏
            self.info_text.config(state="normal")
            self.info_text.insert(tk.END, "\n请点击下方按钮进行操作\n")
            self.info_text.insert(tk.END, "开始对战 - 开始下一回合\n")
            self.info_text.insert(tk.END, "帮助 - 查看帮助信息\n")
            self.info_text.insert(tk.END, "重置游戏 - 重新开始游戏\n")
            self.info_text.insert(tk.END, "退出 - 退出游戏\n")
            self.info_text.config(state="disabled")
    
    def show_help(self):
        """显示帮助信息"""
        self.info_text.config(state="normal")
        self.info_text.delete(1.0, tk.END)
        self.info_text.insert(tk.END, "=== 帮助信息 ===\n\n")
        self.info_text.insert(tk.END, "可用棋子：\n")
        self.info_text.insert(tk.END, "工兵、排长、连长、营长、团长、旅长、师长、军长、司令、炸弹、地雷、军旗\n\n")
        self.info_text.insert(tk.END, "命令：\n")
        self.info_text.insert(tk.END, "start - 开始对战\n")
        self.info_text.insert(tk.END, "help - 显示帮助信息\n")
        self.info_text.insert(tk.END, "reset - 重置游戏\n")
        self.info_text.insert(tk.END, "exit - 退出游戏\n")
        self.info_text.config(state="disabled")
    
    def reset_game(self):
        """重置游戏"""
        self.game_state = {
            'player1': {'name': '玩家1', 'pieces': {}, 'mines_cleared': 0, 'flag_captured': False},
            'player2': {'name': '玩家2', 'pieces': {}, 'mines_cleared': 0, 'flag_captured': False},
            'current_turn': 'player1',
            'game_over': False,
            'winner': None
        }
        self.initialize_game()
    
    def exit_game(self):
        """退出游戏"""
        if messagebox.askyesno("退出", "确定要退出游戏吗？"):
            self.root.destroy()
    
    def run(self):
        """运行游戏协助"""
        # 启动GUI主循环
        self.root.mainloop()

if __name__ == "__main__":
    assistant = JunqiAssistant()
    assistant.run()
