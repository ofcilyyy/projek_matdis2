from collections import deque, defaultdict

# ==============================================================================
# KASUS A: TOPOLOGICAL SORT (KAHN'S) & CRITICAL PATH METHOD (CPM)
# ==============================================================================
def analisis_cicd_pipeline():
    # Data durasi modul (menit)
    durasi = {
        'M1': 4, 'M2': 6, 'M3': 8, 'M4': 7,
        'M5': 5, 'M6': 9, 'M7': 6, 'M8': 4
    }
    
    # Data dependensi (prasyarat -> modul berikutnya)
    edges = [
        ('M1', 'M2'), ('M1', 'M3'),
        ('M2', 'M4'), ('M2', 'M5'),
        ('M3', 'M4'),
        ('M4', 'M6'), ('M4', 'M7'),
        ('M5', 'M6'),
        ('M6', 'M8'), ('M7', 'M8')
    ]
    
    graph = defaultdict(list)
    in_degree = {m: 0 for m in durasi}
    
    for u, v in edges:
        graph[u].append(v)
        in_degree[v] += 1
        
    # 1. Topological Sort & Forward Pass (ES, EF)
    queue = deque([m for m in durasi if in_degree[m] == 0])
    topo_order = []
    es = {m: 0 for m in durasi}
    ef = {}
    
    while queue:
        u = queue.popleft()
        topo_order.append(u)
        ef[u] = es[u] + durasi[u]
        
        for v in graph[u]:
            es[v] = max(es[v], ef[u])
            in_degree[v] -= 1
            if in_degree[v] == 0:
                queue.append(v)
                
    total_waktu = max(ef.values())
    
    # 2. Backward Pass (LS, LF) & Slack Time
    lf = {m: total_waktu for m in durasi}
    ls = {}
    slack = {}
    
    for u in reversed(topo_order):
        for v in graph[u]:
            lf[u] = min(lf[u], ls[v])
        ls[u] = lf[u] - durasi[u]
        slack[u] = ls[u] - es[u]
        
    critical_path = [m for m in topo_order if slack[m] == 0]
    
    print("=== HASIL KASUS A: CI/CD PIPELINE ===")
    print(f"Urutan Topologis Valid : {' -> '.join(topo_order)}")
    print(f"Total Waktu Minimum    : {total_waktu} menit")
    print(f"Jalur Kritis           : {' -> '.join(critical_path)}\n")
    print(f"{'Modul':<6} | {'Durasi':<6} | {'ES':<4} | {'EF':<4} | {'LS':<4} | {'LF':<4} | {'Slack':<5}")
    print("-" * 48)
    for m in durasi:
        print(f"{m:<6} | {durasi[m]:<6} | {es[m]:<4} | {ef[m]:<4} | {ls[m]:<4} | {lf[m]:<4} | {slack[m]:<5}")
    print("\n")


# ==============================================================================
# KASUS B: BELLMAN-FORD SHORTEST PATH (DENGAN BOBOT NEGATIF)
# ==============================================================================
def analisis_routing_jaringan():
    vertices = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6', 'S7']
    edges = [
        ('S1', 'S2', 12), ('S1', 'S3', 7),
        ('S2', 'S4', 5),  ('S2', 'S5', 18),
        ('S3', 'S2', 4),  ('S3', 'S4', 6),  ('S3', 'S5', 20),
        ('S4', 'S5', 7),  ('S4', 'S6', 9),
        ('S5', 'S6', -3), ('S5', 'S7', 11),
        ('S6', 'S7', 8)
    ]
    
    source, target = 'S1', 'S7'
    dist = {v: float('inf') for v in vertices}
    parent = {v: None for v in vertices}
    dist[source] = 0
    
    # Relaksasi sebanyak |V| - 1 iterasi
    for i in range(len(vertices) - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                parent[v] = u
                updated = True
        if not updated:
            break
            
    # Cek siklus negatif
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            raise ValueError("Graf mengandung siklus negatif!")
            
    # Rekonstruksi rute tercepat
    path = []
    curr = target
    while curr is not None:
        path.append(curr)
        curr = parent[curr]
    path.reverse()
    
    print("=== HASIL KASUS B: OPTIMASI ROUTING SERVER ===")
    print(f"Rute Tercepat (S1 -> S7) : {' -> '.join(path)}")
    print(f"Total Latensi Minimum    : {dist[target]} ms\n")
    print("Jarak Terpendek dari S1 ke Setiap Node:")
    for v in vertices:
        print(f"  S1 -> {v} : {dist[v]} ms")

if __name__ == "__main__":
    analisis_cicd_pipeline()
    analisis_routing_jaringan()