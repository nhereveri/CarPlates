import Foundation

func debugPrint(
    _ message: String,
    file: String = #fileID,
    line: Int = #line,
    function: String = #function
) {
    #if DEBUG
    Swift.debugPrint("[\(file):\(line)] \(function)")
    Swift.debugPrint("[\(file):\(line)] \(message)")
    Swift.debugPrint("")
    #endif
}
