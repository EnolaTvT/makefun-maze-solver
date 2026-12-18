import os,sys
from array import array
def solve(data):
    out=[]
    for maze in data.split(b'\n\n'):
        if not maze.strip():
            continue
        lines=maze.split(b'\n')
        if lines[-1]==b'':
            lines.pop()
        R=len(lines);C=len(lines[0])
        grid=b''.join(lines)
        s=grid.find(83);e=grid.find(69)
        dist=array('i',[-1])*(R*C)
        dist[s]=0
        q=[s];head=0;found=-1
        while head<len(q) and found<0:
            cur=q[head];head+=1
            d=dist[cur]+1
            r,c=divmod(cur,C)
            if r:
                n=cur-C
                if dist[n]<0 and grid[n]!=35:
                    if n==e:found=d;break
                    dist[n]=d;q.append(n)
            if r+1<R:
                n=cur+C
                if dist[n]<0 and grid[n]!=35:
                    if n==e:found=d;break
                    dist[n]=d;q.append(n)
            if c:
                n=cur-1
                if dist[n]<0 and grid[n]!=35:
                    if n==e:found=d;break
                    dist[n]=d;q.append(n)
            if c+1<C:
                n=cur+1
                if dist[n]<0 and grid[n]!=35:
                    if n==e:found=d;break
                    dist[n]=d;q.append(n)
        out.append(str(found))
    return '\n'.join(out)+'\n'
def main():
    if os.path.isdir('/input') and os.listdir('/input'):
        name=sorted(os.listdir('/input'))[0]
        data=open('/input/'+name,'rb').read()
        os.makedirs('/output',exist_ok=True)
        open('/output/'+name.rsplit('.',1)[0]+'.out','w').write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
main()
