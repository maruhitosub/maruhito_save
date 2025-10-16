def basic_move():
	if get_pos_y() == get_world_size()-1:
		move(East)
		move(North)
	else:
		move(North)

def plant_pumpkin():
	beared_pumpkin = 0
	for i in range(get_world_size()**2):
		if can_harvest() and get_entity_type() == Entities.Pumpkin:
			beared_pumpkin += 1
			basic_move()
		elif get_entity_type() == Entities.Dead_Pumpkin:
			plant(Entities.Pumpkin)
			basic_move()
		elif get_entity_type() != Entities.Pumpkin and can_harvest():
			harvest()
			if get_ground_type() == Grounds.Grassland:
				till()
			plant(Entities.Pumpkin)
			basic_move()
		else:
			if get_ground_type() == Grounds.Grassland:
				till()
			plant(Entities.Pumpkin)
			basic_move()
	if beared_pumpkin == get_world_size()**2:
		harvest()

