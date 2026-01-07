class Solution:
    def maximumTime(self, time: str) -> str:
        time = list(time)
        
        # First digit of hour
        if time[0] == '?':
            time[0] = '2' if time[1] == '?' or time[1] <= '3' else '1'
        
        # Second digit of hour
        if time[1] == '?':
            time[1] = '3' if time[0] == '2' else '9'
        
        # First digit of minute
        if time[3] == '?':
            time[3] = '5'
        
        # Second digit of minute
        if time[4] == '?':
            time[4] = '9'
        
        return ''.join(time)