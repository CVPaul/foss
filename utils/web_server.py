import socket
import select
import os

class WebServer:
    def __init__(self):
        self.host = '0.0.0.0'
        self.port = 80
        self.socket = None
        self.started = False
        
    def start(self):
        """启动Web服务器"""
        try:
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.socket.bind((self.host, self.port))
            self.socket.listen(5)
            self.socket.setblocking(False) # 非阻塞模式
            self.started = True
            print(f"Web服务器已启动 http://{self.host}:{self.port}")
            return True
        except Exception as e:
            print(f"启动Web服务器失败: {e}")
            return False

    def handle_request(self, robot):
        """处理传入的请求 (非阻塞)"""
        if not self.started:
            return

        try:
            # 检查是否有新连接
            r, _, _ = select.select([self.socket], [], [], 0)
            if not r:
                return

            conn, addr = self.socket.accept()
            conn.settimeout(0.5) # 给一点超时时间读取数据
            
            try:
                request = conn.recv(1024).decode()
                # print(f"收到请求: {request[:50]}...")
                
                # 简单解析
                request_line = request.split('\r\n')[0]
                method, path, _ = request_line.split(' ')
                
                if path == '/':
                    self.serve_file(conn, '/web/index.html')
                elif path.startswith('/api/move'):
                    self.handle_move(conn, path, robot)
                elif path.startswith('/api/face'):
                    self.handle_face(conn, path, robot)
                elif path.startswith('/api/explore'):
                    self.handle_explore(conn, path, robot)
                else:
                    self.send_response(conn, 404, "Not Found")
                    
            except Exception as e:
                print(f"请求处理错误: {e}")
            finally:
                conn.close()
                
        except OSError:
            pass
        except Exception as e:
            print(f"服务器错误: {e}")

    def send_response(self, conn, status_code, content, content_type="text/plain"):
        """发送HTTP响应"""
        response = f"HTTP/1.1 {status_code} OK\r\nContent-Type: {content_type}\r\nAccess-Control-Allow-Origin: *\r\nConnection: close\r\n\r\n{content}"
        conn.send(response.encode())

    def serve_file(self, conn, filepath):
        """发送文件内容"""
        try:
            if filepath.startswith('/'):
                filepath = filepath[1:] # 去掉开头的 /
                
            with open(filepath, 'r') as f:
                content = f.read()
                self.send_response(conn, 200, content, "text/html")
        except Exception as e:
            print(f"无法读取文件 {filepath}: {e}")
            self.send_response(conn, 404, "File Not Found")

    def handle_move(self, conn, path, robot):
        """处理运动指令"""
        # 解析参数 /api/move?dir=forward
        try:
            query = path.split('?')[1]
            params = dict(p.split('=') for p in query.split('&'))
            direction = params.get('dir')
            
            # 由于在Web控制模式下，我们可能需要暂停自动行为（Exploration等）
            # 这里简单地只是执行电机命令，但更好的做法是切换到 'MANUAL' 状态
            # 目前暂时直接控制
            
            if direction == 'forward':
                robot.motors.forward()
            elif direction == 'backward':
                robot.motors.backward()
            elif direction == 'left':
                robot.motors.turn_left()
            elif direction == 'right':
                robot.motors.turn_right()
            elif direction == 'stop':
                robot.motors.stop()
            
            self.send_response(conn, 200, "OK")
        except Exception as e:
            self.send_response(conn, 500, str(e))

    def handle_face(self, conn, path, robot):
        """处理表情指令"""
        from display.faces import NORMAL, HAPPY, SAD, ANGRY, SLEEPING, SURPRISED
        
        # 映射字符串到表情变量
        faces = {
            'normal': NORMAL,
            'happy': HAPPY,
            'sad': SAD,
            'angry': ANGRY,
            'sleep': SLEEPING,
            'surprised': SURPRISED
        }
        
        try:
            query = path.split('?')[1]
            params = dict(p.split('=') for p in query.split('&'))
            face_name = params.get('type')
            
            if face_name in faces:
                robot.animator.show_face(faces[face_name])
                # 设置手动模式标志和超时时间
                robot.manual_face = True
                robot.manual_face_timeout = time.ticks_add(time.ticks_ms(), 5000)  # 5秒后恢复
                self.send_response(conn, 200, "OK")
            else:
                self.send_response(conn, 400, "Unknown Face")
        except Exception as e:
            self.send_response(conn, 500, str(e))

    def handle_explore(self, conn, path, robot):
        """处理探索模式指令"""
        import config
        from behaviors.explore import on_enter_explore
        from behaviors.idle import on_enter_idle
        
        try:
            query = path.split('?')[1]
            params = dict(p.split('=') for p in query.split('&'))
            action = params.get('action')
            
            if action == 'start':
                # 进入探索模式
                robot.manual_face = False
                robot.sm.change_state(config.STATE_EXPLORE)
                on_enter_explore(robot)
                self.send_response(conn, 200, "Explore Started")
            elif action == 'stop':
                # 停止探索，回到待机
                robot.motors.stop()
                robot.sm.change_state(config.STATE_IDLE)
                on_enter_idle(robot)
                self.send_response(conn, 200, "Explore Stopped")
            else:
                self.send_response(conn, 400, "Unknown Action")
        except Exception as e:
            self.send_response(conn, 500, str(e))
