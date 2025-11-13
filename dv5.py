import open3d as o3d
import numpy as np

mesh = o3d.io.read_triangle_mesh("dice.ply")
print("Original Mesh")
print("Vertices:", np.asarray(mesh.vertices).shape[0])
print("Triangles:", np.asarray(mesh.triangles).shape[0])
print("Has colors:", mesh.has_vertex_colors())
print("Has normals:", mesh.has_vertex_normals())
o3d.visualization.draw_geometries([mesh], window_name="Original Mesh")

pcd = mesh.sample_points_uniformly(number_of_points=5000)
pcd.estimate_normals(search_param=o3d.geometry.KDTreeSearchParamHybrid(radius=0.1, max_nn=30))
pcd.orient_normals_consistent_tangent_plane(30)
print("\nPoint Cloud")
print("Points:", np.asarray(pcd.points).shape[0])
print("Has colors:", pcd.has_colors())
o3d.visualization.draw_geometries([pcd], window_name="Point Cloud")

mesh_reconstructed, densities = o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(pcd, depth=8)
bbox = mesh.get_axis_aligned_bounding_box()
mesh_reconstructed = mesh_reconstructed.crop(bbox)
print("\nReconstructed Mesh")
print("Vertices:", np.asarray(mesh_reconstructed.vertices).shape[0])
print("Triangles:", np.asarray(mesh_reconstructed.triangles).shape[0])
print("Has colors:", mesh_reconstructed.has_vertex_colors())
o3d.visualization.draw_geometries([mesh_reconstructed], window_name="Reconstructed Mesh")

voxel_grid = o3d.geometry.VoxelGrid.create_from_point_cloud(pcd, voxel_size=0.05)
print("\nVoxel Grid")
print("Voxels:", len(voxel_grid.get_voxels()))
print("Has colors:", voxel_grid.has_colors())
o3d.visualization.draw_geometries([voxel_grid], window_name="Voxel Grid")

plane = o3d.geometry.TriangleMesh.create_box(width=2, height=0.01, depth=2)
plane.translate([-1, -0.5, -1])
plane.paint_uniform_color([0.7, 0.7, 0.7])
o3d.visualization.draw_geometries([mesh, plane], window_name="Mesh + Plane")

points = np.asarray(pcd.points)
mask = points[:, 1] <= -0.5
pcd_clipped = o3d.geometry.PointCloud()
pcd_clipped.points = o3d.utility.Vector3dVector(points[mask])
mesh_clipped = mesh_reconstructed.crop(o3d.geometry.AxisAlignedBoundingBox(min_bound=np.min(points[mask], axis=0),
                                                                          max_bound=np.max(points[mask], axis=0)))
print("\nClipped Mesh")
print("Remaining points:", len(pcd_clipped.points))
print("Vertices:", np.asarray(mesh_clipped.vertices).shape[0])
print("Triangles:", np.asarray(mesh_clipped.triangles).shape[0])
print("Has colors:", mesh_clipped.has_vertex_colors())
print("Has normals:", mesh_clipped.has_vertex_normals())
o3d.visualization.draw_geometries([mesh_clipped], window_name="Clipped Mesh")

vertices = np.asarray(mesh_clipped.vertices)
colors = vertices[:, 2]
colors = (colors - colors.min()) / (colors.max() - colors.min())
mesh_clipped.vertex_colors = o3d.utility.Vector3dVector(np.stack([colors, np.zeros_like(colors), 1-colors], axis=1))

min_idx = np.argmin(vertices[:, 2])
max_idx = np.argmax(vertices[:, 2])
extremes_spheres = [
    o3d.geometry.TriangleMesh.create_sphere(radius=0.02).translate(vertices[min_idx]),
    o3d.geometry.TriangleMesh.create_sphere(radius=0.02).translate(vertices[max_idx])
]
for s in extremes_spheres:
    s.paint_uniform_color([1, 0, 0])

print("\nColor Gradient + Extremes")
print("Min Z:", vertices[min_idx])
print("Max Z:", vertices[max_idx])
o3d.visualization.draw_geometries([mesh_clipped] + extremes_spheres, window_name="Color Gradient + Extremes")
