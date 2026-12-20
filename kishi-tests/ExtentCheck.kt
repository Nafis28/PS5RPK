package app.ps5rpk.client.settings

fun main() {
    val trigger = Extent()
    check(trigger.toString() == "no samples")
    trigger.add(Float.NaN)
    trigger.add(Float.POSITIVE_INFINITY)
    check(trigger.toString() == "no samples")
    trigger.add(0.45f)
    check(trigger.toString() == "0.45 / 0.45 / 0.45")
    listOf(0f, 0.5f, 1f, 0f).forEach(trigger::add)
    check(trigger.toString() == "0.0 / 1.0 / 0.0")
    val stick = Extent()
    listOf(-1f, 0f, 1f, -0.05f, Float.NaN).forEach(stick::add)
    check(stick.toString() == "-1.0 / 1.0 / -0.05")
    check(trigger.toString() == "0.0 / 1.0 / 0.0")
    println("6 axis checks passed")
}
