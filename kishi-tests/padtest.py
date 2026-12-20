from pathlib import Path
s=Path('android/app/src/main/java/app/ps5rpk/client/session/StreamInput.kt').read_text(encoding="utf-8")
fn=s[s.index('fun syncGamepads'):s.index('fun onInputDevicesChanged')]
Path('PadCheck.kt').write_text('''
data class InputDevice(val id:Int, val name:String)
var lastControllerDeviceId:Int? = null
val axisLayouts = mutableSetOf<Int>()
val profiles = mutableSetOf<Int>()
var releases=0
var sends=0
fun releaseAll(){releases++}
fun forgetInputDevice(id:Int){axisLayouts.remove(id); lastControllerDeviceId=null}
fun onInputDevicesChanged(){profiles.clear()}
fun sendControllerState(){sends++}
fun inputProfile(id:Int){profiles.add(id)}
fun axisLayout(d:InputDevice){axisLayouts.add(d.id)}
'''+fn+'''
fun main(){
 val usb = InputDevice(9,"Razer Kishi V2")
 val other = InputDevice(2,"Other")
 syncGamepads(emptyList(),true)
 check(lastControllerDeviceId==null && sends==1)
 syncGamepads(listOf(other,usb),false)
 check(lastControllerDeviceId==9 && profiles==setOf(2,9))
 syncGamepads(listOf(usb),true)
 check(lastControllerDeviceId==9 && releases==0 && sends==2)
 syncGamepads(emptyList(),false)
 check(lastControllerDeviceId==null && releases==1 && axisLayouts.isEmpty())
 syncGamepads(listOf(usb.copy(id=11)),false)
 check(lastControllerDeviceId==11 && profiles==setOf(11))
 syncGamepads(listOf(usb.copy(id=12)),false)
 check(lastControllerDeviceId==12 && releases==2 && axisLayouts==setOf(12))
 println("6 controller sync checks passed with simulated devices")
}
''')
