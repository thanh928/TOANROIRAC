import random
import math
from collections import deque, defaultdict
import heapq

class SocialNetworkModel:
    def __init__(self):
        self.graph = defaultdict(list)  # Adjacency list
        self.users_data = {}
        self.node_positions = {}
        
    def generate_sample_data(self, num_users=100):
        """Tạo dữ liệu mẫu cho 100 người dùng"""
        print("Đang tạo dữ liệu mẫu...")
        
        # Tạo thông tin người dùng
        for i in range(num_users):
            user_id = f"USER_{i+1:03d}"
            username = f"user_{i+1}"
            followers_count = random.randint(50, 1000)
            friends_count = random.randint(20, 500)
            
            self.users_data[user_id] = {
                'username': username,
                'followers_count': followers_count,
                'friends_count': friends_count
            }
        
        # Tạo mối quan hệ theo dõi (follow)
        for i in range(num_users):
            user_id = f"USER_{i+1:03d}"
            
            # Mỗi người theo dõi từ 10-50 người ngẫu nhiên
            num_following = random.randint(10, 50)
            following = random.sample([u for u in self.users_data.keys() if u != user_id], 
                                    min(num_following, num_users-1))
            
            for target_user in following:
                self.graph[user_id].append(target_user)
        
        print(f"Đã tạo dữ liệu mẫu với {num_users} người dùng")
        
    def basic_network_analysis(self):
        """Phân tích cơ bản mạng xã hội"""
        print("\n" + "="*60)
        print("PHÂN TÍCH CƠ BẢN MẠNG XÃ HỘI")
        print("="*60)
        
        num_nodes = len(self.users_data)
        num_edges = sum(len(followers) for followers in self.graph.values())
        
        # Tính mật độ mạng (density)
        max_possible_edges = num_nodes * (num_nodes - 1)
        density = num_edges / max_possible_edges if max_possible_edges > 0 else 0
        
        basic_stats = {
            'Số lượng người dùng': num_nodes,
            'Số lượng mối quan hệ': num_edges,
            'Mật độ mạng': f"{density:.6f}",
            'Số thành phần liên thông': self.count_connected_components()
        }
        
        for key, value in basic_stats.items():
            print(f"{key}: {value}")
        
        return basic_stats
    
    def count_connected_components(self):
        """Đếm số thành phần liên thông (weakly connected)"""
        visited = set()
        components = 0
        
        # Tạo đồ thị vô hướng
        undirected_graph = defaultdict(list)
        for node in self.graph:
            for neighbor in self.graph[node]:
                undirected_graph[node].append(neighbor)
                undirected_graph[neighbor].append(node)
        
        for node in self.users_data.keys():
            if node not in visited:
                components += 1
                self._bfs_undirected(node, undirected_graph, visited)
        
        return components
    
    def _bfs_undirected(self, start, graph, visited):
        """BFS cho đồ thị vô hướng"""
        queue = deque([start])
        visited.add(start)
        
        while queue:
            node = queue.popleft()
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
    
    def calculate_centrality_measures(self):
        """Tính toán các chỉ số centrality"""
        print("\n" + "="*60)
        print("TÍNH TOÁN CHỈ SỐ CENTRALITY")
        print("="*60)
        
        centrality_measures = {}
        
        # 1. Degree Centrality
        print("1. Đang tính Degree Centrality...")
        centrality_measures['degree'] = self._calculate_degree_centrality()
        
        # 2. Betweenness Centrality
        print("2. Đang tính Betweenness Centrality...")
        centrality_measures['betweenness'] = self._calculate_betweenness_centrality()
        
        # 3. Closeness Centrality
        print("3. Đang tính Closeness Centrality...")
        centrality_measures['closeness'] = self._calculate_closeness_centrality()
        
        # 4. PageRank (đơn giản hóa)
        print("4. Đang tính PageRank...")
        centrality_measures['pagerank'] = self._calculate_pagerank()
        
        return centrality_measures
    
    def _calculate_degree_centrality(self):
        """Tính Degree Centrality"""
        n = len(self.users_data)
        if n <= 1:
            return {}
        
        centrality = {}
        for node in self.users_data.keys():
            # Degree centrality = số node kề / (tổng node - 1)
            in_degree = sum(1 for followers in self.graph.values() if node in followers)
            centrality[node] = in_degree / (n - 1)
        
        return centrality
    
    def _calculate_betweenness_centrality(self):
        """Tính Betweenness Centrality (Brandes algorithm đơn giản hóa)"""
        print("   (Quá trình này có thể mất vài phút với 100 users)...")
        nodes = list(self.users_data.keys())
        betweenness = {node: 0.0 for node in nodes}
        
        # Lấy mẫu 20 node để tính (để tiết kiệm thời gian)
        sample_nodes = random.sample(nodes, min(20, len(nodes)))
        
        for source in sample_nodes:
            # Shortest path từ source đến tất cả nodes
            dist = {node: float('inf') for node in nodes}
            dist[source] = 0
            paths = {node: [] for node in nodes}
            paths[source] = [[source]]
            
            queue = deque([source])
            
            while queue:
                current = queue.popleft()
                for neighbor in self.graph.get(current, []):
                    if dist[neighbor] == float('inf'):
                        dist[neighbor] = dist[current] + 1
                        queue.append(neighbor)
                    
                    if dist[neighbor] == dist[current] + 1:
                        for path in paths[current]:
                            paths[neighbor].append(path + [neighbor])
            
            # Tính betweenness
            for target in nodes:
                if source != target and paths[target]:
                    total_paths = len(paths[target])
                    for path in paths[target]:
                        for node in path[1:-1]:  # Bỏ source và target
                            if node in betweenness:
                                betweenness[node] += 1.0 / total_paths
        
        # Chuẩn hóa
        n = len(nodes)
        if n > 2:
            for node in betweenness:
                betweenness[node] /= ((n - 1) * (n - 2))
        
        return betweenness
    
    def _calculate_closeness_centrality(self):
        """Tính Closeness Centrality"""
        nodes = list(self.users_data.keys())
        closeness = {}
        
        for node in nodes:
            total_distance = 0
            reachable_nodes = 0
            
            # BFS để tính khoảng cách
            dist = {n: float('inf') for n in nodes}
            dist[node] = 0
            queue = deque([node])
            
            while queue:
                current = queue.popleft()
                for neighbor in self.graph.get(current, []):
                    if dist[neighbor] == float('inf'):
                        dist[neighbor] = dist[current] + 1
                        queue.append(neighbor)
                        total_distance += dist[neighbor]
                        reachable_nodes += 1
            
            if reachable_nodes > 0 and total_distance > 0:
                closeness[node] = reachable_nodes / total_distance
            else:
                closeness[node] = 0
        
        return closeness
    
    def _calculate_pagerank(self, damping=0.85, max_iter=100):
        """Tính PageRank đơn giản"""
        nodes = list(self.users_data.keys())
        n = len(nodes)
        if n == 0:
            return {}
        
        # Khởi tạo
        pagerank = {node: 1.0 / n for node in nodes}
        
        for _ in range(max_iter):
            new_pagerank = {}
            for node in nodes:
                rank = (1 - damping) / n
                
                # Cộng contribution từ các node trỏ đến
                for source_node in nodes:
                    if node in self.graph.get(source_node, []):
                        out_degree = len(self.graph.get(source_node, []))
                        if out_degree > 0:
                            rank += damping * pagerank[source_node] / out_degree
                
                new_pagerank[node] = rank
            
            pagerank = new_pagerank
        
        return pagerank
    
    def identify_influential_users(self, centrality_measures, top_k=10):
        """Xác định người dùng có ảnh hưởng nhất"""
        print("\n" + "="*60)
        print("XÁC ĐỊNH NGƯỜI DÙNG CÓ ẢNH HƯỞNG")
        print("="*60)
        
        influential_users = {}
        
        for measure_name, measure_dict in centrality_measures.items():
            if measure_dict:
                sorted_users = sorted(measure_dict.items(), key=lambda x: x[1], reverse=True)[:top_k]
                influential_users[measure_name] = sorted_users
        
        return influential_users
    
    def display_influential_users(self, influential_users):
        """Hiển thị người dùng có ảnh hưởng"""
        for measure_name, users in influential_users.items():
            print(f"\nTOP 10 NGƯỜI ẢNH HƯỞNG THEO {measure_name.upper()}:")
            print("-" * 50)
            
            for i, (user_id, score) in enumerate(users, 1):
                user_info = self.users_data.get(user_id, {})
                username = user_info.get('username', 'N/A')
                followers = user_info.get('followers_count', 'N/A')
                friends = user_info.get('friends_count', 'N/A')
                
                print(f"{i:2d}. {user_id} ({username})")
                print(f"    Điểm số: {score:.6f}")
                print(f"    Followers: {followers} | Friends: {friends}")
    
    def community_detection_louvain(self):
        """Phát hiện cộng đồng sử dụng thuật toán Louvain đơn giản hóa"""
        print("\n" + "="*60)
        print("PHÁT HIỆN CỘNG ĐỒNG (Louvain đơn giản)")
        print("="*60)
        
        # Tạo đồ thị vô hướng
        undirected_graph = defaultdict(list)
        for node in self.graph:
            for neighbor in self.graph[node]:
                undirected_graph[node].append(neighbor)
                undirected_graph[neighbor].append(node)
        
        # Thuật toán Louvain đơn giản hóa
        communities = self._simple_louvain(undirected_graph)
        
        # Thống kê cộng đồng
        comm_stats = defaultdict(list)
        for node, comm_id in communities.items():
            comm_stats[comm_id].append(node)
        
        print(f"Phát hiện được {len(comm_stats)} cộng đồng:")
        for comm_id, members in comm_stats.items():
            print(f"  Cộng đồng {comm_id}: {len(members)} thành viên")
            if len(members) <= 5:
                print(f"    Thành viên: {', '.join(members[:3])}...")
        
        return comm_stats
    
    def _simple_louvain(self, graph, max_iter=10):
        """Thuật toán Louvain đơn giản hóa"""
        nodes = list(graph.keys())
        
        # Bước 1: Mỗi node là một cộng đồng
        communities = {node: i for i, node in enumerate(nodes)}
        
        for iteration in range(max_iter):
            improved = False
            
            for node in nodes:
                current_comm = communities[node]
                best_comm = current_comm
                best_gain = 0
                
                # Tính modularity gain khi chuyển sang cộng đồng lân cận
                neighbors = graph.get(node, [])
                neighbor_comms = defaultdict(int)
                for neighbor in neighbors:
                    neighbor_comms[communities[neighbor]] += 1
                
                for new_comm, count in neighbor_comms.items():
                    if new_comm != current_comm:
                        # Tính gain đơn giản (dựa trên số kết nối)
                        gain = count - len([n for n in neighbors if communities[n] == current_comm])
                        
                        if gain > best_gain:
                            best_gain = gain
                            best_comm = new_comm
                
                if best_comm != current_comm:
                    communities[node] = best_comm
                    improved = True
            
            if not improved:
                break
        
        return communities
    
    def generate_recommendations(self, influential_users, communities):
        """Tạo khuyến nghị dựa trên phân tích"""
        print("\n" + "="*60)
        print("KHUYẾN NGHỊ")
        print("="*60)
        
        print("Dựa trên phân tích, chúng tôi đề xuất:")
        
        # Khuyến nghị từ degree centrality
        if 'degree' in influential_users:
            top_influencers = influential_users['degree'][:5]
            print(f"\n1. HỢP TÁC TIẾP THỊ VỚI:")
            for user_id, score in top_influencers:
                username = self.users_data[user_id]['username']
                followers = self.users_data[user_id]['followers_count']
                print(f"   - {username} (Ảnh hưởng: {score:.4f}, Followers: {followers})")
        
        # Khuyến nghị từ betweenness centrality
        if 'betweenness' in influential_users:
            top_bridges = influential_users['betweenness'][:3]
            print(f"\n2. CẦU NỐI QUAN TRỌNG:")
            for user_id, score in top_bridges:
                username = self.users_data[user_id]['username']
                print(f"   - {username} (Khả năng kết nối: {score:.4f})")
        
        # Khuyến nghị từ cộng đồng
        if communities:
            print(f"\n3. CHIẾN LƯỢC CỘNG ĐỒNG:")
            print(f"   - Tập trung vào {len(communities)} cộng đồng độc lập")
            largest_comm = max(communities.values(), key=len)
            print(f"   - Cộng đồng lớn nhất có {len(largest_comm)} thành viên")
            
            # Tìm influencer trong cộng đồng lớn nhất
            if 'degree' in influential_users:
                comm_influencers = [
                    (user, score) for user, score in influential_users['degree'] 
                    if user in largest_comm
                ][:3]
                if comm_influencers:
                    print(f"   - Influencer trong cộng đồng lớn: {comm_influencers[0][0]}")
    
    def export_results(self, basic_stats, influential_users, communities):
        """Xuất kết quả ra file"""
        print("\n" + "="*60)
        print("XUẤT KẾT QUẢ")
        print("="*60)
        
        # Tạo file CSV
        with open('social_network_analysis.csv', 'w', encoding='utf-8') as f:
            # Header
            f.write("user_id,username,followers_count,friends_count,in_degree,out_degree")
            for measure in influential_users.keys():
                f.write(f",{measure}_score")
            f.write("\n")
            
            # Dữ liệu
            for user_id, user_info in self.users_data.items():
                in_degree = sum(1 for followers in self.graph.values() if user_id in followers)
                out_degree = len(self.graph.get(user_id, []))
                
                f.write(f"{user_id},{user_info['username']},{user_info['followers_count']},{user_info['friends_count']},{in_degree},{out_degree}")
                
                for measure_name in influential_users.keys():
                    score = next((s for u, s in influential_users.get(measure_name, []) if u == user_id), 0)
                    f.write(f",{score:.6f}")
                
                f.write("\n")
        
        print("Đã xuất kết quả ra file: social_network_analysis.csv")
        
        # Xuất báo cáo tổng quan
        with open('social_network_report.txt', 'w', encoding='utf-8') as f:
            f.write("BÁO CÁO PHÂN TÍCH MẠNG XÃ HỘI\n")
            f.write("="*50 + "\n\n")
            
            f.write("THỐNG KÊ CƠ BẢN:\n")
            for key, value in basic_stats.items():
                f.write(f"- {key}: {value}\n")
            
            f.write("\nNGƯỜI DÙNG CÓ ẢNH HƯỞNG NHẤT:\n")
            for measure_name, users in influential_users.items():
                f.write(f"\n{measure_name.upper()}:\n")
                for i, (user_id, score) in enumerate(users[:5], 1):
                    username = self.users_data[user_id]['username']
                    f.write(f"  {i}. {username} (điểm: {score:.4f})\n")
            
            f.write(f"\nCỘNG ĐỒNG:\n")
            f.write(f"- Tổng số cộng đồng: {len(communities)}\n")
            for comm_id, members in list(communities.items())[:5]:
                f.write(f"- Cộng đồng {comm_id}: {len(members)} thành viên\n")
        
        print("Đã xuất báo cáo ra file: social_network_report.txt")

def main():
    """Hàm chính thực hiện toàn bộ phân tích"""
    print("BAT DAU PHAN TICH MANG XA HOI")
    print("="*60)
    
    # Khởi tạo model
    model = SocialNetworkModel()
    
    # Tạo dữ liệu mẫu
    model.generate_sample_data(100)
    
    # Phân tích cơ bản
    basic_stats = model.basic_network_analysis()
    
    # Tính toán centrality measures
    centrality_measures = model.calculate_centrality_measures()
    
    # Xác định người ảnh hưởng
    influential_users = model.identify_influential_users(centrality_measures)
    model.display_influential_users(influential_users)
    
    # Phát hiện cộng đồng
    communities = model.community_detection_louvain()
    
    # Tạo khuyến nghị
    model.generate_recommendations(influential_users, communities)
    
    # Xuất kết quả
    model.export_results(basic_stats, influential_users, communities)
    
    print("\nHOAN THANH PHAN TICH!")
    print("\nCAC FILE DA TAO:")
    print("   - social_network_analysis.csv: Du lieu chi tiet")
    print("   - social_network_report.txt: Bao cao tong quan")

if __name__ == "__main__":
    main()