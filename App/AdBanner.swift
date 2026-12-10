import SwiftUI
import UIKit
import GoogleMobileAds

/// 画面下部に置く AdMob のアンカー型アダプティブバナー。
/// 広告ユニットIDは Info.plist の AdMobBannerUnitID（ビルド設定 ADMOB_BANNER_ID）から読む。
enum AdMob {
    static func start() {
        MobileAds.shared.start(completionHandler: nil)
    }

    static var bannerUnitID: String {
        Bundle.main.object(forInfoDictionaryKey: "AdMobBannerUnitID") as? String
            ?? "ca-app-pub-3940256099942544/2934735716"
    }
}

struct AdBanner: View {
    /// 幅は画面幅で決め打ちする（縦画面固定のアプリなので回転は考えない）。
    /// 幅が決まる前に読み込むと、画面に収まらないサイズの広告が返ることがある。
    private let adSize: AdSize = {
        let width = UIApplication.shared.connectedScenes
            .compactMap { ($0 as? UIWindowScene)?.screen.bounds.width }.first ?? 375
        return currentOrientationAnchoredAdaptiveBanner(width: width)
    }()

    var body: some View {
        BannerRepresentable(adSize: adSize)
            .frame(height: cgSize(for: adSize).height)
            .frame(maxWidth: .infinity)
            .clipped()
            .background(.bar)
            .accessibilityLabel("広告")
    }
}

private struct BannerRepresentable: UIViewRepresentable {
    let adSize: AdSize

    func makeUIView(context: Context) -> BannerView {
        let banner = BannerView(adSize: adSize)
        banner.adUnitID = AdMob.bannerUnitID
        DispatchQueue.main.async {
            banner.rootViewController = UIApplication.shared.adRootViewController
            banner.load(Request())
        }
        return banner
    }

    func updateUIView(_ banner: BannerView, context: Context) {}
}

private extension UIApplication {
    var adRootViewController: UIViewController? {
        let windows = connectedScenes.compactMap { $0 as? UIWindowScene }.flatMap(\.windows)
        var vc = (windows.first(where: \.isKeyWindow) ?? windows.first)?.rootViewController
        while let presented = vc?.presentedViewController { vc = presented }
        return vc
    }
}
