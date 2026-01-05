import osmnx as ox
import networkx as nx
import folium
import requests

# Fungsi geocoding dari alamat ke koordinat
def geocode_alamat(alamat):
    url = f"https://nominatim.openstreetmap.org/search?q={alamat}&format=json"
    headers = {"User-Agent": "Astar-Routing-Script"}
    response = requests.get(url, headers=headers)
    data = response.json()
    if data:
        return float(data[0]['lat']), float(data[0]['lon'])
    else:
        raise ValueError(f"Alamat tidak ditemukan: {alamat}")

# User input alamat
alamat_awal = input("Masukkan alamat asal (contoh: Jl. Raya Kenjeran No.300, Surabaya): ")
alamat_tujuan = input("Masukkan alamat tujuan (contoh: Jl. Kalijudan No.98, Surabaya): ")

# Ubah alamat ke koordinat
start_coords = geocode_alamat(alamat_awal)
end_coords = geocode_alamat(alamat_tujuan)

# Ambil graf jalan di Surabaya Timur
lokasi_area = "Surabaya, Surabaya, Indonesia"
G = ox.graph_from_point(start_coords, dist=3000, network_type='drive')


# Cari simpul terdekat di graf
start_node = ox.distance.nearest_nodes(G, start_coords[1], start_coords[0])
end_node = ox.distance.nearest_nodes(G, end_coords[1], end_coords[0])

# Cari rute menggunakan A*
route = nx.astar_path(G, start_node, end_node, weight='length')

# Visualisasi rute dengan folium
m = folium.Map(location=start_coords, zoom_start=14)
route_coords = [(G.nodes[n]['y'], G.nodes[n]['x']) for n in route]
folium.PolyLine(route_coords, color='blue', weight=5).add_to(m)
folium.Marker(start_coords, popup="Gudang", icon=folium.Icon(color='green')).add_to(m)
folium.Marker(end_coords, popup="Pelanggan", icon=folium.Icon(color='red')).add_to(m)

# Simpan hasil ke file HTML
m.save("rute_user_input.html")
print("\n✅ Peta rute berhasil dibuat!")
print("📁 Silakan buka file 'rute_user_input.html' di browser.")
