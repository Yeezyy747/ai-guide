// Watches the Claude Mac app and plays a sound when a reply finishes or it needs permission.
// It only reads the window; it never clicks or types.
import AppKit
import ApplicationServices

func value(_ e: AXUIElement, _ name: String) -> CFTypeRef? {
    var v: CFTypeRef?
    return AXUIElementCopyAttributeValue(e, name as CFString, &v) == .success ? v : nil
}

struct Scan { var busy = false; var allow = false; var deny = false; var page = "" }

func walk(_ e: AXUIElement, _ depth: Int, _ left: inout Int, _ s: inout Scan) {
    if depth > 60 || left <= 0 { return }
    left -= 1
    let role = value(e, "AXRole") as? String ?? ""
    if role == "AXWebArea", let url = value(e, "AXURL") as? URL, url.absoluteString.contains("claude") {
        s.page = url.absoluteString
    }
    if role == "AXButton" {
        for key in ["AXDescription", "AXTitle"] {
            let t = (value(e, key) as? String ?? "").lowercased()
            if t.isEmpty || t.count > 40 { continue }
            if t == "stop response" || t == "stop generating" || t == "stop" { s.busy = true }
            if t.hasPrefix("allow") || t.hasPrefix("always allow") { s.allow = true }
            if t.hasPrefix("deny") || t.hasPrefix("decline") { s.deny = true }
        }
    }
    for child in value(e, "AXChildren") as? [AXUIElement] ?? [] {
        walk(child, depth + 1, &left, &s)
    }
}

func scan() -> Scan? {
    guard let app = NSRunningApplication.runningApplications(withBundleIdentifier: "com.anthropic.claudefordesktop").first
    else { return nil }
    let root = AXUIElementCreateApplication(app.processIdentifier)
    AXUIElementSetAttributeValue(root, "AXManualAccessibility" as CFString, kCFBooleanTrue)
    guard let windows = value(root, "AXWindows") as? [AXUIElement], !windows.isEmpty else { return nil }
    var s = Scan(), left = 20000
    for w in windows { walk(w, 0, &left, &s) }
    return s
}

func run(_ path: String, _ args: [String]) {
    let p = Process()
    p.executableURL = URL(fileURLWithPath: path)
    p.arguments = args
    try? p.run()
}

var lastAlert: [String: Date] = [:]
func alert(_ sound: String, _ text: String) {
    if let last = lastAlert[sound], Date().timeIntervalSince(last) < 15 { return }
    lastAlert[sound] = Date()
    run("/usr/bin/afplay", ["/System/Library/Sounds/\(sound).aiff"])
    run("/usr/bin/osascript", ["-e", "display notification \"\(text)\" with title \"Claude app\""])
}

if CommandLine.arguments.contains("--check") {
    if let s = scan() { print("trusted=\(AXIsProcessTrusted()) busy=\(s.busy) ask=\(s.allow && s.deny)") }
    else { print("trusted=\(AXIsProcessTrusted()) no Claude window found") }
    exit(0)
}

// Asks macOS to show the Accessibility prompt for this app if needed.
_ = AXIsProcessTrustedWithOptions([kAXTrustedCheckOptionPrompt.takeUnretainedValue() as String: true] as CFDictionary)

var state = "idle", page = "", quietSince: Date?
Timer.scheduledTimer(withTimeInterval: 1.5, repeats: true) { _ in
    guard let s = scan() else { return }
    // Opening a different chat is not a finished reply.
    if s.page != page { page = s.page; state = "idle"; quietSince = nil }
    let now = s.allow && s.deny ? "ask" : s.busy ? "busy" : "idle"
    if state == "busy" && now == "idle" {
        if quietSince == nil { quietSince = Date() }
        if Date().timeIntervalSince(quietSince!) < 6 { return }
        alert("Glass", "Finished. Waiting for your reply")
    }
    quietSince = nil
    if now == "ask" && state != "ask" { alert("Sosumi", "Needs your permission") }
    state = now
}
RunLoop.main.run()
