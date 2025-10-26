from flask import Flask, render_template, request
import networkx as nx
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import io
import base64
import heapq
from collections import defaultdict

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dijkstra-secret-key-2025'

class DijkstraVisualizer:
    """Class để chạy thuật toán Dijkstra với tracking từng bước"""
    
    def __init__(self):
        self.steps = []
    
    def dijkstra_with_steps(self, graph, start, end):
        """
        Thuật toán Dijkstra với tracking từng bước chi tiết
        
        Args:
            graph: dict of dict - {node: {neighbor: weight}}
            start: đỉnh bắt đầu
            end: đỉnh kết thúc
            
        Returns:
            path: list các đỉnh trên đường đi ngắn nhất
            distance: tổng khoảng cách
            steps: list các bước thực thi
        """
        # Khởi tạo
        distances = {node: float('inf') for node in graph}
        distances[start] = 0
        previous = {node: None for node in graph}
        unvisited = set(graph.keys())
        pq = [(0, start)]
        
        # Bước 1: Khởi tạo
        self.steps.append({
            'step': 1,
            'action': f'Khởi tạo: Đặt khoảng cách đến {start} = 0, các đỉnh khác = ∞',
            'current_node': start,
            'distances': distances.copy(),
            'unvisited': sorted(list(unvisited)),
            'pseudocode_line': 5,
            'dist_table': self._format_distances(distances)
        })
        
        step_count = 2
        
        # Vòng lặp chính
        while pq and unvisited:
            current_dist, current = heapq.heappop(pq)
            
            if current not in unvisited:
                continue
            
            # Bước: Chọn đỉnh
            self.steps.append({
                'step': step_count,
                'action': f'Chọn đỉnh {current} với khoảng cách {current_dist}',
                'current_node': current,
                'distances': distances.copy(),
                'unvisited': sorted(list(unvisited)),
                'pseudocode_line': 9,
                'dist_table': self._format_distances(distances)
            })
            step_count += 1
            
            if current == end:
                # Đã tìm thấy đường đi ngắn nhất
                self.steps.append({
                    'step': step_count,
                    'action': f'✅ Đã tìm thấy đường đi ngắn nhất đến {end}!',
                    'current_node': end,
                    'distances': distances.copy(),
                    'unvisited': sorted(list(unvisited)),
                    'pseudocode_line': 18,
                    'dist_table': self._format_distances(distances)
                })
                break
            
            # Xử lý các đỉnh kề
            for neighbor, weight in graph[current].items():
                if neighbor in unvisited:
                    alt = distances[current] + weight
                    
                    if alt < distances[neighbor]:
                        distances[neighbor] = alt
                        previous[neighbor] = current
                        heapq.heappush(pq, (alt, neighbor))
                        
                        # Bước: Cập nhật khoảng cách
                        self.steps.append({
                            'step': step_count,
                            'action': f'Cập nhật khoảng cách đến {neighbor} = {alt} (qua {current})',
                            'current_node': current,
                            'distances': distances.copy(),
                            'unvisited': sorted(list(unvisited)),
                            'pseudocode_line': 15,
                            'dist_table': self._format_distances(distances),
                            'highlight_edge': (current, neighbor)
                        })
                        step_count += 1
            
            unvisited.remove(current)
            
            # Bước: Đánh dấu đã thăm
            self.steps.append({
                'step': step_count,
                'action': f'Đánh dấu đỉnh {current} đã thăm',
                'current_node': current,
                'distances': distances.copy(),
                'unvisited': sorted(list(unvisited)),
                'pseudocode_line': 10,
                'dist_table': self._format_distances(distances)
            })
            step_count += 1
        
        # Xây dựng đường đi
        path = []
        current = end
        while current is not None:
            path.insert(0, current)
            current = previous[current]
        
        return path, distances[end], self.steps
    
    def _format_distances(self, distances):
        """Format bảng khoảng cách để hiển thị"""
        return {k: (v if v != float('inf') else '∞') for k, v in distances.items()}


def draw_graph_with_path(G, pos, path=None):
    """Vẽ đồ thị với theme đen đỏ"""
    fig, ax = plt.subplots(figsize=(12, 8))
    fig.patch.set_facecolor('#000000')
    ax.set_facecolor('#000000')
    
    # Vẽ tất cả edges với màu xám
    nx.draw_networkx_edges(G, pos, 
                          edge_color='#666666',
                          width=2,
                          alpha=0.6,
                          ax=ax)
    
    # Highlight path nếu có
    if path and len(path) > 1:
        path_edges = list(zip(path, path[1:]))
        nx.draw_networkx_edges(G, pos,
                              edgelist=path_edges,
                              edge_color='#ff0000',
                              width=5,
                              alpha=1.0,
                              ax=ax)
    
    # Vẽ nodes với màu sắc phù hợp
    node_colors = []
    for node in G.nodes():
        if path and node == path[0]:
            node_colors.append('#00ff00')  # Start: green
        elif path and node == path[-1]:
            node_colors.append('#ff00ff')  # End: magenta
        elif path and node in path:
            node_colors.append('#ff0000')  # Path: red
        else:
            node_colors.append('#1a1a1a')  # Others: dark gray
    
    nx.draw_networkx_nodes(G, pos,
                          node_color=node_colors,
                          node_size=1000,
                          edgecolors='#dc3545',
                          linewidths=3,
                          ax=ax)
    
    # Labels
    nx.draw_networkx_labels(G, pos,
                           font_color='#ffffff',
                           font_size=14,
                           font_weight='bold',
                           ax=ax)
    
    # Edge labels (weights)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos,
                                 edge_labels=edge_labels,
                                 font_color='#ffff00',
                                 font_size=11,
                                 font_weight='bold',
                                 bbox=dict(boxstyle='round,pad=0.4',
                                          facecolor='#1a1a1a',
                                          edgecolor='#dc3545',
                                          alpha=0.9),
                                 ax=ax)
    
    ax.axis('off')
    plt.tight_layout()
    
    # Convert to base64
    buf = io.BytesIO()
    plt.savefig(buf, format='png', 
               facecolor='#000000',
               bbox_inches='tight',
               dpi=120)
    buf.seek(0)
    img_data = base64.b64encode(buf.getvalue()).decode('utf-8')
    plt.close(fig)
    
    return img_data


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    img_data = None
    edges_input = ""
    start = ""
    end = ""
    steps_data = None
    
    # Dữ liệu mẫu khi load trang
    if request.method == "GET":
        edges_input = """A B 4
A C 2
B C 1
B D 5
C D 8
C E 10
D E 2
D F 6
E F 3"""
        start = "A"
        end = "F"
    
    if request.method == "POST":
        action = request.form.get("action")
        edges_input = request.form.get("edges", "").strip()
        start = request.form.get("start", "").strip().upper()
        end = request.form.get("end", "").strip().upper()
        
        # Xóa dữ liệu
        if action == "clear":
            edges_input, start, end = "", "", ""
            return render_template("index.html", 
                                 result=None, 
                                 img_data=None,
                                 edges_input=edges_input, 
                                 start=start, 
                                 end=end,
                                 steps_data=None)
        
        # Xây dựng đồ thị
        G = nx.Graph()
        graph_dict = {}
        
        try:
            # Parse edges
            for line in edges_input.split("\n"):
                parts = line.strip().split()
                if len(parts) < 3:
                    continue
                
                u, v = parts[0].upper(), parts[1].upper()
                w = int(parts[2])
                
                if w < 0:
                    raise ValueError("Trọng số không được âm")
                
                G.add_edge(u, v, weight=w)
                
                # Build adjacency dict for custom Dijkstra
                if u not in graph_dict:
                    graph_dict[u] = {}
                if v not in graph_dict:
                    graph_dict[v] = {}
                graph_dict[u][v] = w
                graph_dict[v][u] = w
            
            if not graph_dict:
                raise ValueError("Không có cạnh hợp lệ nào được nhập")
            
            # Validate nodes exist
            if start not in graph_dict:
                result = f"❌ Lỗi: Đỉnh {start} không tồn tại trong đồ thị!"
                return render_template("index.html",
                                     result=result,
                                     img_data=None,
                                     edges_input=edges_input,
                                     start=start,
                                     end=end,
                                     steps_data=None)
            
            if end not in graph_dict:
                result = f"❌ Lỗi: Đỉnh {end} không tồn tại trong đồ thị!"
                return render_template("index.html",
                                     result=result,
                                     img_data=None,
                                     edges_input=edges_input,
                                     start=start,
                                     end=end,
                                     steps_data=None)
            
            # Layout cho đồ thị
            pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
            
            if action == "find_path":
                # Sử dụng custom Dijkstra với step tracking
                visualizer = DijkstraVisualizer()
                path, distance, steps = visualizer.dijkstra_with_steps(
                    graph_dict, start, end
                )
                
                if distance == float('inf'):
                    result = f"❌ Không tìm thấy đường đi từ {start} đến {end}!"
                    img_data = draw_graph_with_path(G, pos, None)
                else:
                    result = f"✅ Đường đi ngắn nhất từ {start} đến {end}: " \
                            f"{' → '.join(path)} " \
                            f"(Khoảng cách: {distance})"
                    steps_data = steps
                    img_data = draw_graph_with_path(G, pos, path)
                
            elif action == "draw_graph":
                result = "📊 Đã vẽ toàn bộ đồ thị"
                img_data = draw_graph_with_path(G, pos, None)
            
        except ValueError as ve:
            result = f"❌ Lỗi định dạng: {ve}"
        except Exception as e:
            result = f"❌ Lỗi: {str(e)}"
    
    return render_template("index.html",
                         result=result,
                         img_data=img_data,
                         edges_input=edges_input,
                         start=start,
                         end=end,
                         steps_data=steps_data)


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
