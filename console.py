import os;import threading;from datetime import datetime;from colorama import init,Fore,Style
class Console:
    def __init__(self)->None:
        init(autoreset=True);self.print_lock=threading.Lock();self.colors={"green":Fore.GREEN,"red":Fore.RED,"yellow":Fore.YELLOW,"blue":Fore.BLUE,"magenta":Fore.MAGENTA,"cyan":Fore.CYAN,"white":Fore.WHITE,"black":Fore.BLACK,"reset":Style.RESET_ALL,"lightblack":Fore.LIGHTBLACK_EX,"lightred":Fore.LIGHTRED_EX,"lightgreen":Fore.LIGHTGREEN_EX,"lightyellow":Fore.LIGHTYELLOW_EX,"lightblue":Fore.LIGHTBLUE_EX,"lightmagenta":Fore.LIGHTMAGENTA_EX,"lightcyan":Fore.LIGHTCYAN_EX,"lightwhite":Fore.LIGHTWHITE_EX}

    def clear(self):os.system("cls" if os.name=="nt" else "clear")

    def timestamp(self):return datetime.now().strftime("%H:%M:%S")

    def dated_timestamp(self):return datetime.now().strftime("%d:%H:%M:%S")

    def _opt(self,c,obj):return f" [{self.colors[c]}{obj}{self.colors['white']}]" if obj else ""

    def regened(self,m,obj=""):
        with self.print_lock:print(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors['lightblue']}REGENED {self.colors['lightblack']}-{self.colors['white']} {m}{self._opt('lightblue',obj)}{self.colors['reset']}")

    def success(self,m,obj=""):
        with self.print_lock:print(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors['lightgreen']}SUCCESS {self.colors['lightblack']}-{self.colors['white']} {m}{self._opt('lightgreen',obj)}{self.colors['reset']}")

    def revoked(self,m,obj=""):
        with self.print_lock:print(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors['lightgreen']}REVOKED {self.colors['lightblack']}-{self.colors['white']} {m}{self._opt('lightgreen',obj)}{self.colors['reset']}")

    def failed(self,m,obj=""):
        with self.print_lock:print(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors['lightred']}FAILED  {self.colors['lightblack']}-{self.colors['white']} {m}{self._opt('lightred',obj)}{self.colors['reset']}")

    def warning(self,m,obj=""):
        with self.print_lock:print(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors['lightyellow']}WARN    {self.colors['lightblack']}-{self.colors['white']} {m}{self._opt('lightyellow',obj)}{self.colors['reset']}")

    def info(self,m,obj=""):
        with self.print_lock:print(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors['lightblue']}INFO    {self.colors['lightblack']}-{self.colors['white']} {m}{self._opt('lightblue',obj)}{self.colors['reset']}")

    def custom(self,m,obj,color):
        with self.print_lock:print(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors[color.upper()]}{color.upper()} {self.colors['lightblack']}-{self.colors['white']} {m}{self._opt(color.lower(),obj)}{self.colors['reset']}")

    def input(self,m):
        with self.print_lock:return input(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors['lightcyan']}INPUT   {self.colors['lightblack']}-{self.colors['white']} {m}{self.colors['reset']}")

    def error(self,m,obj=""):
        with self.print_lock:print(f"{self.colors['lightblack']}{self.timestamp()} » {self.colors['lightred']}FAILED  {self.colors['lightblack']}-{self.colors['white']} {m}{self._opt('lightred',obj)}{self.colors['reset']}")
log=Console()