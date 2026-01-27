# 状态机管理

class StateMachine:
    """简单状态机"""
    
    def __init__(self, initial_state):
        """
        初始化状态机
        
        Args:
            initial_state: 初始状态
        """
        self.current_state = initial_state
        self.previous_state = None
        self.state_handlers = {}
        self.transition_handlers = {}
        self.state_enter_time = 0
    
    def register_state(self, state, handler):
        """
        注册状态处理函数
        
        Args:
            state: 状态值
            handler: 处理函数, 签名: handler(sm, elapsed_ms) -> new_state or None
        """
        self.state_handlers[state] = handler
    
    def register_transition(self, from_state, to_state, handler):
        """
        注册状态转换处理函数
        
        Args:
            from_state: 起始状态
            to_state: 目标状态
            handler: 处理函数, 签名: handler(sm)
        """
        key = (from_state, to_state)
        self.transition_handlers[key] = handler
    
    def change_state(self, new_state):
        """
        切换状态
        
        Args:
            new_state: 新状态
        """
        import time
        
        if new_state == self.current_state:
            return
        
        # 调用转换处理器
        key = (self.current_state, new_state)
        if key in self.transition_handlers:
            self.transition_handlers[key](self)
        
        self.previous_state = self.current_state
        self.current_state = new_state
        self.state_enter_time = time.ticks_ms()
    
    def update(self):
        """
        更新状态机 (在主循环中调用)
        """
        import time
        
        if self.current_state not in self.state_handlers:
            return
        
        handler = self.state_handlers[self.current_state]
        elapsed = time.ticks_diff(time.ticks_ms(), self.state_enter_time)
        
        new_state = handler(self, elapsed)
        if new_state is not None and new_state != self.current_state:
            self.change_state(new_state)
    
    def get_elapsed_ms(self):
        """获取当前状态持续时间(毫秒)"""
        import time
        return time.ticks_diff(time.ticks_ms(), self.state_enter_time)
