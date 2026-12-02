# 2026-12-02T12:49:52.892843100
import vitis

client = vitis.create_client()
client.set_workspace(path="bias3_vitis")

platform = client.get_component(name="SoC_DUT")
status = platform.build()

status = platform.build()

comp = client.get_component(name="SoC_app")
comp.build()

status = platform.build()

comp.build()

