# Import the api
from mcpi_addons.minecraft import Minecraft
# Initialize the api
mc = Minecraft.create()
mc.player.setTilePos(11,11,11)
mc.postToChat("Why am I here?")
mc.setBlocks(10,10,10,20,20,20,3)
mc.setBlocks(11,11,11,19,19,19,0)
mc.setBlocks(14,14,14,17,17,17,3)
