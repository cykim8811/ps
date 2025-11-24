def solution(h, w, sx, sy, tx, ty, k):
    sx, sy = sy - 1, sx - 1
    tx, ty = ty - 1, tx - 1
    
    res = []
    dx = abs(tx - sx)
    dy = abs(ty - sy)
    x, y = sx, sy
    if (dx + dy) % 2 != k % 2:
        return "impossible"
    if dx + dy > k:
        return "impossible"
    # d l r u
    while k:
        dx = abs(tx - x)
        dy = abs(ty - y)
        print(x, y, tx, ty, k)
        if dx + dy > k: return "What?"
        if dx + dy == k: break
        
        # d
        if y < h - 1:
            y += 1
            k -= 1
            res += "d"
            continue
        
        # l
        if x >= 1:
            x -= 1
            k -= 1
            res += "l"
            continue
        
        # r
        if x < w - 1:
            x += 1
            k -= 1
            res += "r"
            continue
        
        # u
        if y >= 1:
            y -= 1
            k -= 1
            res += "u"
            continue
        
    
    dx = abs(tx - x)
    dy = abs(ty - y)
    
    if ty > y:
        res += "d" * dy
    if tx < x:
        res += "l" * dx
    if tx > x:
        res += "r" * dx
    if ty < y:
        res += "u" * dy
    
    return "".join(res)
    