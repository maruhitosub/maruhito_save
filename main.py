import f1
import f0
def plant_Carrot(): # ニンジンを植える
	if get_ground_type() == Grounds.Grassland:
		till()
	if can_harvest():
		harvest()
	plant(Entities.Carrot)
	f1.basic_move()

def plant_Hay(): # 干し草を植える
	if get_ground_type() != Grounds.Grassland:
		till()
	if can_harvest():
		harvest()
	plant(Entities.Grass)  
	f1.basic_move()
		
def watering(minimum_water_level): # 水やり
	if get_water() < minimum_water_level:
		use_item(Items.Water)

def plant_Wood():# 木を植える
	if get_ground_type() != Grounds.Grassland:
		till()
	if can_harvest():
		harvest()
	# 偶数マスに木、奇数マスに茂みを植える
	if get_pos_x() % 2 == 0:
		if get_pos_y() % 2 == 0:
			plant(Entities.Tree)
		else:
			plant(Entities.Bush)
	else:
		if get_pos_y() % 2 == 0:
			plant(Entities.Bush)
		else:
			plant(Entities.Tree)
	f1.basic_move()

def fertilizing():
	use_item(Items.Fertilizer)
	harvest()

def plant_Sunflower(): # ひまわりを植える
	if get_ground_type() == Grounds.Grassland:
		till()
	if can_harvest():
		harvest()
	plant(Entities.Sunflower)
	f1.basic_move()

while True:
	fertilizing()
	watering(0.1)
	plant_Wood()
	plant_Carrot()
	plant_Hay()
	plant_Sunflower()



