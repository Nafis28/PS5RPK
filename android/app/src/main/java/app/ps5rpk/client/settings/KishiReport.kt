// SPDX-License-Identifier: LicenseRef-AGPL-3.0-only-OpenSSL
package app.ps5rpk.client.settings

import android.view.InputDevice
import android.view.KeyEvent
import android.view.MotionEvent
import app.ps5rpk.client.common.ControllerProfiles

/** In-memory only. Collects gamepad data only while the controller test is visible. */
internal class KishiReport {
    private val devices = linkedMapOf<Int, String>()
    private val axes = linkedMapOf<Pair<Int, Int>, Extent>()
    private val buttons = ArrayDeque<String>()
    private var removals = 0

    fun device(d: InputDevice) {
        if (d.id in devices || devices.size >= 8) return
        devices[d.id] = buildString {
            appendLine("#${d.id} ${d.name.take(80)} VID=${d.vendorId} PID=${d.productId}")
            for (r in d.motionRanges.filter { it.source and InputDevice.SOURCE_JOYSTICK == InputDevice.SOURCE_JOYSTICK }) {
                appendLine("${MotionEvent.axisToString(r.axis)} ${r.min}..${r.max} flat=${r.flat}")
                axes[d.id to r.axis] = Extent()
            }
        }
    }

    fun removed(id: Int) {
        if (id in devices) removals++
    }

    fun key(e: KeyEvent) {
        val d = e.device ?: return
        if (!ControllerProfiles.isGameController(d) || e.repeatCount != 0) return
        val code = e.keyCode
        if (!KeyEvent.isGamepadButton(code) && code !in KeyEvent.KEYCODE_DPAD_UP..KeyEvent.KEYCODE_DPAD_CENTER &&
            code !in listOf(KeyEvent.KEYCODE_MEDIA_RECORD, KeyEvent.KEYCODE_BACK, KeyEvent.KEYCODE_BUTTON_MODE) &&
            !e.isFromSource(InputDevice.SOURCE_GAMEPAD)) return
        device(d)
        if (buttons.size == 64) buttons.removeFirst()
        val action = if (e.action == KeyEvent.ACTION_DOWN) "down" else "up"
        buttons.addLast("#${d.id} ${KeyEvent.keyCodeToString(code)} scan=${e.scanCode} $action")
    }

    fun motion(e: MotionEvent) {
        if (!e.isFromSource(InputDevice.SOURCE_JOYSTICK)) return
        val d = e.device ?: return
        device(d)
        for ((index, extent) in axes) if (index.first == d.id) {
            for (h in 0 until e.historySize) extent.add(e.getHistoricalAxisValue(index.second, h))
            extent.add(e.getAxisValue(index.second))
        }
    }

    fun summary() = buildString {
        appendLine("PS5RPK 0.3.0 / Android SDK ${android.os.Build.VERSION.SDK_INT}")
        if (devices.isEmpty()) appendLine("No gamepad detected.")
        devices.values.forEach { append(it) }
        appendLine("Disconnects: $removals")
        appendLine("Observed min / max / last")
        for ((index, extent) in axes)
            appendLine("#${index.first} ${MotionEvent.axisToString(index.second)} $extent")
        appendLine("Recent buttons (up to 64)")
        buttons.forEach { appendLine(it) }
    }
}
