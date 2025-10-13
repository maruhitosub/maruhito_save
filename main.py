def plant_Carrot():
	if get_ground_type() == Grounds.Grassland:
		till()
	if can_harvest():
		harvest()
	plant(Entities.Carrot)
	move(North)

def plant_Hay():
	if get_ground_type() != Grounds.Grassland:
		till()
	if can_harvest():
		harvest()
	plant(Entities.Grass)  
	move(North)
		
def watering(minimum_water_level):
	if get_water() < minimum_water_level:
		use_item(Items.Water)

def plant_Wood():
	if get_ground_type() != Grounds.Grassland:
		till()
	if can_harvest():
		harvest()
	plant(Entities.Bush)
	move(North)

while True:
	watering(0.1)
	
	# 毎回現在のアイテム数をチェック
	num_wood = num_items(Items.Wood)
	num_Hay = num_items(Items.Hay)
	
	if num_wood < 50:
		plant_Wood()
	elif num_Hay < 50:
		plant_Hay()
	else:
		plant_Carrot()
		
	
	

