# PCB placement study

70 x 50 mm, provisional four-layer stack: L1 signals/components, L2 continuous ground, L3 power, L4 signals. No copper in the antenna keep-out on any layer; confirm exact Espressif module variant and antenna clearance before layout. The module is at the board edge; the illustrated keep-out is a placeholder, not a verified manufacturer clearance.

Placement coordinates are body envelopes, not pad coordinates. Footprint names are candidates, not verified library assignments. D1, D2, F1 and switches require exact part selection. Keep CAN transceiver, TVS and termination close to J2; route CANH/CANL together over continuous ground, with impedance and spacing determined by fabricator stack-up. Keep ADC filter close to GPIO34 and away from CAN and antenna. Keep BME280 away from heat sources and provide ambient airflow. Place bypass capacitors at supply pins during detailed layout. External regulated 3.3 V only. No vehicle connection.

Before fabrication: verify all pin assignments against datasheets, select exact parts, create native schematic and ERC, import verified footprints, refine placement and antenna keep-out, route all nets, fill planes, run DRC, review Gerbers and assembly files. No native CAD board, routed copper, Gerbers or ERC/DRC are supplied at this stage. The SVG is a mechanical planning illustration only.
