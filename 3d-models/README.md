# AimEye 3D-Printed Mechanical Models

This directory contains 14 supplied STL models related to the AimEye mechanical structure and camera/laser mounts. The 12 standalone STL files are preserved under their original names; the STL member of the supplied ZIP archive is extracted here, and the separately supplied laser-pod STL is included under its original model filename. The ZIP archive itself is not included.

The model files were copied without changing their bytes: no geometry was edited, repaired, scaled, converted, or compressed.

## Measurement and inspection method

The supplied assembly-preview HTML identifies its measurements as millimeters. The dimensions below are therefore reported in millimeters, calculated as `max - min` for each raw STL coordinate axis (X, Y, Z). No model was rotated or normalized to a print orientation, and the STL format itself does not store a unit.

All 14 files parse as binary STL and contain finite vertex coordinates. Mesh checks count near-zero-area facets (cross-product magnitude <= 1e-10) and exact-coordinate edge incidence: a closed edge-manifold has no boundary edges and no edge shared by more than two facets. The audit is a geometry check, not a slicer or printability certification; coincident-vertex edge counting can flag separate or overlapping shells. No model was repaired.

The role of the C270 mount and laser pod is supported by those labels in the supplied assembly preview. Other role descriptions below are tentative and based on filenames, visible shape, and the project notes; no fit or assembly test was performed. The supplied project notes describe the mechanical structure as PETG, but an STL does not specify a print material.

## STL inventory and summary

| STL file | Dimensions (X x Y x Z, mm) | Triangles | Role and visible form | Mesh audit |
|---|---:|---:|---|---|
| [BASE_V10_side_tray_100x60mm_4mm_clean_gussets.stl](STL/BASE_V10_side_tray_100x60mm_4mm_clean_gussets.stl) | 210.6079 x 33.3181 x 181.7371 | 11,154 | Tentative: side tray/base member; the rendered model has a long slotted, braced form. | Closed edge-manifold; 3 near-zero-area facets. |
| [C270_Mount_Sleek_Pro_Recessed.stl](STL/C270_Mount_Sleek_Pro_Recessed.stl) | 32.9343 x 21.0502 x 13.6221 | 13,660 | Confirmed as the C270 mount by the supplied assembly preview; compact camera-mount form. | Not edge-manifold: 1,220 boundary edges and 1,074 edges shared by more than two facets. |
| [CAP_V10 (1).stl](STL/CAP_V10%20%281%29.stl) | 20.2986 x 3.5000 x 20.2993 | 2,060 | Purpose to be confirmed; thin circular cap-like form with a central opening. | Closed edge-manifold. |
| [DEVIA_board_3D_mode_CASE (1).stl](STL/DEVIA_board_3D_mode_CASE%20%281%29.stl) | 57.0215 x 14.5000 x 70.4379 | 10,326 | Tentative: board case/enclosure, based on the filename; fit to a specific board is unverified. | Closed edge-manifold. |
| [LOWER_ARM_PULLEY_SUPPORT_V10 (1).stl](STL/LOWER_ARM_PULLEY_SUPPORT_V10%20%281%29.stl) | 52.9910 x 92.5741 x 14.5000 | 3,568 | Tentative: lower-arm pulley support, based on the filename and bracket-like form. | Closed edge-manifold. |
| [LOWER_ARM_V11_by_mikeq.stl](STL/LOWER_ARM_V11_by_mikeq.stl) | 92.2128 x 13.0000 x 46.0000 | 3,512 | Tentative: lower arm/linkage, based on the filename and elongated form. | Closed edge-manifold; 3 near-zero-area facets. |
| [PULLEY_60_V10.stl](STL/PULLEY_60_V10.stl) | 43.2356 x 43.2356 x 23.7000 | 28,038 | Tentative: belt-drive pulley; the rendered form is circular and flanged. | Closed edge-manifold. |
| [PULLEY_80_V10.stl](STL/PULLEY_80_V10.stl) | 53.0000 x 52.9954 x 10.5000 | 77,060 | Tentative: belt-drive pulley; the rendered form is a circular ring/flange. | Closed edge-manifold. |
| [UPPER_ARM_MOTOR_HOLDER_LEFT_V10.stl](STL/UPPER_ARM_MOTOR_HOLDER_LEFT_V10.stl) | 12.0732 x 43.9110 x 14.2500 | 5,576 | Tentative: left-side motor holder, based on the filename and bracket-like form. | Closed edge-manifold; 10 near-zero-area facets. |
| [UPPER_ARM_MOTOR_HOLDER_RIGHT_V10.stl](STL/UPPER_ARM_MOTOR_HOLDER_RIGHT_V10.stl) | 21.1622 x 52.0000 x 15.0000 | 3,674 | Tentative: right-side motor holder, based on the filename and bracket-like form. | Closed edge-manifold. |
| [UPPER_ARM_V10.stl](STL/UPPER_ARM_V10.stl) | 92.0795 x 52.0000 x 18.0000 | 4,954 | Tentative: upper arm/linkage, based on the filename and elongated arm form. | Closed edge-manifold. |
| [UPPER_ARM_VERTICAL_SUPPORT_V10.stl](STL/UPPER_ARM_VERTICAL_SUPPORT_V10.stl) | 51.9995 x 103.5694 x 14.0000 | 4,252 | Tentative: upper-arm vertical support, based on the filename and plate/bracket form. | Closed edge-manifold. |
| [reduced_color_trimmed_2mm.stl](STL/reduced_color_trimmed_2mm.stl) | 96.0000 x 33.2000 x 58.1509 | 883,964 | Purpose to be confirmed; the rendered geometry is a narrow, complex frame-like form, but the filename does not establish its assembly role. | Not edge-manifold: 1 edge is shared by more than two facets; no boundary edges detected. |
| [Laser_Turret_Pod_60mm_Neck35mm_Final.stl](STL/Laser_Turret_Pod_60mm_Neck35mm_Final.stl) | 59.0000 x 60.0000 x 37.5000 | 243,600 | Confirmed as the laser pod by the supplied assembly preview; pod/neck-shaped form. | Not edge-manifold: 10,172 boundary edges and 16,930 edges shared by more than two facets. |

## Evidence notes

- Dimensions are raw coordinate extents, not a promise of the model's intended print orientation. Some filenames' nominal numbers do not match measured extents; for example, the `PULLEY_60` and `PULLEY_80` files measure about 43.24 mm and 53.00 mm across X/Y, respectively. Do not assume those filename numbers are measured diameters.
- Visual descriptions are based on a rendered preview of the supplied STL geometry. The supplied assembly preview separately labels the C270 mount and laser pod; it does not confirm the intended role or fit of every STL in this inventory.
- The C270 mount, reduced-color model, and laser pod have boundary or non-manifold edge findings. Review these in a slicer or CAD mesh inspector before printing; this repository update intentionally leaves the source geometry unchanged.
- The base filename includes `100x60mm`, while its raw coordinate extents are 210.6079 x 33.3181 x 181.7371 mm. Verify the source CAD orientation/placement before relying on that filename as a size specification.
