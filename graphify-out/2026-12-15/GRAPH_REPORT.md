# Graph Report - k-browser  (2026-12-15)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 2311 nodes · 2914 edges · 177 communities (110 shown, 67 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b19ab64a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- .NET Project Dependencies
- Test Framework Setup
- Solution Structure
- Installer Build Script
- FluentIcon
- PrivateSessionSweepTests
- Source
- AdBlockPopup
- NavigateActiveTab
- PasswordDetailForm
- ftp
- SavePasswordForm
- System
- MySettings
- Source
- AdBlockEngine
- Bookmarks
- Settings
- System.Threading.Tasks
- IconService
- History
- PasswordManagerService
- PrivateSessionService
- System.Windows.Forms
- ftp
- AdBlockRuleSetBuilder
- Bookmarks
- Form1_Load
- MySettings
- System.IO
- History
- PrivateBrowserForm
- UserScriptMatcherTests
- AdBlockerSettings
- downman
- ThemeManager
- CookieViewer
- PrivateBrowserForm
- BackupValidatorTests
- task_manager
- AboutBox
- CookieViewer
- SettingsService
- CredentialCaptureTests
- FaviconServiceTests
- WindowsAuthenticationService
- SiteFilterTests
- DeferredSave
- FormResourceTests
- UserScriptMatcher
- AdBlockerSettings
- K-Browser.Tests
- PrivacySettingsModel
- Rss
- TabLifecycleManager
- AdBlockRuleSetTests
- HistoryRecorderTests
- downman
- CookieItem
- FaviconService
- Form3
- Rss
- IconServiceRenderTests
- AboutBox
- BackupValidator
- CapturePromptGate
- task_manager
- MyBase.Load
- Phising
- SessionService
- PopulateCookiesGrid
- AppManager
- IsActiveTabWebView
- IconBindingTests
- Button1.Click
- PerformanceSettingsService
- PrivacySettingsService
- AutofillSecurityTests
- MemorySaverTests
- AdBlockTrie
- SecureStorageService
- LoadAllSettings
- PageScanTests
- UserScriptManager
- btnOpen_Click
- CredentialEntry
- CloseCurrentTab
- Form4
- gp
- ListItem
- Resources
- RestoreService
- PopulatePasswordsGrid
- LoadTabContentAsync
- SiteFilter
- TabProcessManager
- AppWideIconTests
- NewTabUrlTests
- ProxyArgumentTests
- SettingsLayoutTests
- Form
- BackupService
- tsmCopyUrl_Click
- BrowserInitializationService
- fb
- Form12
- MyApplication
- SaveAllSettingsAsync
- BrowserSwitchesTests
- TestSupport.vb
- WindowsAuthenticationTests
- My
- CookieService
- btnPrivateMode_Click
- ApplyDarkTitleBar
- PrivateBrowserForm_Load
- btnGo_Click
- LoadBlockedSites
- LoadJsDisabledSites
- FtpSecurityTests
- IconToolStripRendererTests
- Bookmarks.vb
- btnDelete_Click
- btnOpenNewTab_Click
- Me.FormClosed
- PrintToolStripMenuItem_Click
- AdBlockRequestFilterTests
- ExternalBrowserTests
- CookieExportService
- PageScanResult
- ExternalBrowser
- FluentIcon.vb
- Form1_FormClosing
- LoadBrandIconsAsync
- btnClearAll_Click
- Form12.vb
- InitializeComponent
- AboutToolStripMenuItem_Click
- CalendarToolStripMenuItem_Click
- CookieToolStripMenuItem_Click
- CookieViewerToolStripMenuItem_Click
- DownloadManagerToolStripMenuItem_Click
- ExitToolStripMenuItem1_Click
- ExitToolStripMenuItem_Click
- Form1_MouseMove
- HideBarToolStripMenuItem_Click
- InternetSettingsToolStripMenuItem_Click
- NewWindowToolStripMenuItem_Click
- SendALinkToolStripMenuItem_Click_1
- SettingsToolStripMenuItem_Click
- ShareThisOnToolStripMenuItem_Click
- ShowNavigationToolStripMenuItem_Click
- ShowToolStripMenuItem_Click
- TaskToolStripMenuItem_Click
- ToolStripButton8_Click
- ToolStripMenuItem2_Click
- ToolStripMenuItem4_Click
- ToolStripTextBox1_Click
- ViewToolStripMenuItem1_Click
- wb_ResizeEnd
- InitializeComponent
- btnBookmark_Click
- btnHome_Click
- btnRefresh_Click
- txtAddress_GotFocus
- btnBrowseDownloads_Click
- btnConfigureAdBlocker_Click
- btnConfigureProxy_Click
- btnExportPasswords_Click
- dgvCookies_CellDoubleClick
- txtCookieSearch_Enter
- txtPasswordSearch_Enter
- txtPasswordSearch_Leave

## God Nodes (most connected - your core abstractions)
1. `Form1` - 166 edges
2. `Form1` - 143 edges
3. `Settings` - 129 edges
4. `Settings` - 66 edges
5. `FluentIcon` - 52 edges
6. `Source` - 41 edges
7. `PrivateBrowserForm` - 35 edges
8. `GetActiveWebView()` - 30 edges
9. `Source` - 29 edges
10. `AdBlockPopup` - 29 edges

## Surprising Connections (you probably didn't know these)
- `K-Browser.Tests` --references--> `net8.0-windows`  [EXTRACTED]
  tests/K-Browser.Tests/K-Browser.Tests.vbproj → k-browser.vbproj
- `K-Browser.Tests` --references--> `Microsoft.NET.Sdk`  [EXTRACTED]
  tests/K-Browser.Tests/K-Browser.Tests.vbproj → k-browser.vbproj
- `New()` --calls--> `InitializeComponent()`  [EXTRACTED]
  SavePasswordForm.vb → SavePasswordForm.Designer.vb
- `New()` --calls--> `InitializeComponent()`  [EXTRACTED]
  Form1.vb → Form1.Designer.vb
- `New()` --calls--> `InitializeComponent()`  [EXTRACTED]
  PrivateBrowserForm.vb → PrivateBrowserForm.Designer.vb

## Import Cycles
- None detected.

## Communities (177 total, 67 thin omitted)

### Community 0 - ".NET Project Dependencies"
Cohesion: 0.01
Nodes (140): Form1, AboutToolStripMenuItem, AccuWeatherToolStripMenuItem, AutoToolStripMenuItem, Back, BackToolStripMenuItem, BingToolStripMenuItem, BlancPageToolStripMenuItem (+132 more)

### Community 1 - "Test Framework Setup"
Cohesion: 0.02
Nodes (126): Settings, btnAddBlock, btnAddJsDomain, btnApply, btnBrowseDownloads, btnCancel, btnConfigureAdBlocker, btnConfigureProxy (+118 more)

### Community 2 - "Solution Structure"
Cohesion: 0.03
Nodes (37): Form1, FileDownload, _badgeTimer, brandDomains, _credentialDetectionService, full, IgnoredUrls, isUserAgentSet (+29 more)

### Community 3 - "Installer Build Script"
Cohesion: 0.04
Nodes (29): BookmarkThisPageToolStripMenuItem_Click(), CopyToolStripMenuItem_Click(), CutToolStripMenuItem_Click(), GetActiveWebView(), GetFocusedTextBox(), largerToolStripMenuItem_Click(), largestToolStripMenuItem_Click(), mediumToolStripMenuItem_Click() (+21 more)

### Community 4 - "FluentIcon"
Cohesion: 0.04
Nodes (52): FluentIcon, ArrowClockwise, ArrowDownload, ArrowEnter, ArrowLeft, ArrowRight, ArrowSync, ArrowUpload (+44 more)

### Community 5 - "PrivateSessionSweepTests"
Cohesion: 0.06
Nodes (34): CookieCsvExportTests, _file, Cookie(), EveryTextColumn_IsNeutralised(), ExistingQuotingRules_StillApply(), ExportRow(), FormulaValue_ThatAlsoNeedsQuoting_IsStillValidCsv(), NameStartingWithAFormulaCharacter_IsPrefixedWithAQuote() (+26 more)

### Community 6 - "Source"
Cohesion: 0.05
Nodes (38): Source, currentLine, currentLine, _currentSearchIndex, DrawString, Else, For, HasMorePages (+30 more)

### Community 7 - "AdBlockPopup"
Cohesion: 0.05
Nodes (39): AdBlockPopup, btnAdBlockSettings, btnClose, btnReload, chkDisableOnSite, colIndex, colTime, colUrl (+31 more)

### Community 8 - "NavigateActiveTab"
Cohesion: 0.05
Nodes (24): AccuWeatherToolStripMenuItem_Click(), BingToolStripMenuItem_Click(), BlancPageToolStripMenuItem_Click(), CheckForUpdatesToolStripMenuItem_Click(), DefualtToolStripMenuItem_Click(), DuckDuckGoToolStripMenuItem_Click(), EBayToolStripMenuItem_Click(), GetHomePageUrl() (+16 more)

### Community 9 - "PasswordDetailForm"
Cohesion: 0.05
Nodes (35): btnClose_Click(), PasswordDetailForm, btnClose, btnDelete, btnTogglePassword, components, lblCreatedCaption, lblCreatedValue (+27 more)

### Community 10 - "ftp"
Cohesion: 0.07
Nodes (28): fb, fb_Load(), Form3, Button1_Click(), Button2_Click(), CheckBox1_CheckedChanged(), InternetSetOption(), UseProxy() (+20 more)

### Community 11 - "SavePasswordForm"
Cohesion: 0.07
Nodes (24): SavePasswordForm, btnNever, btnNotNow, btnSave, components, lblDomain, lblIcon, lblMessage (+16 more)

### Community 12 - "System"
Cohesion: 0.08
Nodes (16): PerformanceSettingsModel, FadeInactiveTabs, PreloadPages, UseHardwareAcceleration, SessionModel, SelectedTab, Tabs, SettingsManager (+8 more)

### Community 13 - "MySettings"
Cohesion: 0.07
Nodes (26): My, MySettings, addedHandler, addedHandlerLockObject, defaultInstance, AdBlockDisabledSites, AdBlockLastUpdateCheck, AdBlockUpdateSchedule (+18 more)

### Community 14 - "Source"
Cohesion: 0.07
Nodes (26): Source, btnCopy, btnFindNext, btnFindPrev, btnPrint, btnSave, btnToggleWrap, CloseToolStripMenuItem (+18 more)

### Community 15 - "AdBlockEngine"
Cohesion: 0.10
Nodes (22): AdBlockEngine, FallbackDomains, _initialLoad, LockObj, _rules, TabBlockedCounts, TabBlockedItems, CheckAndAutoUpdateListsAsync() (+14 more)

### Community 16 - "Bookmarks"
Cohesion: 0.07
Nodes (25): Bookmarks, btnAddBookmark, btnAddFolder, btnDelete, btnEdit, btnOpen, btnOpenNewTab, cmsBookmarks (+17 more)

### Community 17 - "Settings"
Cohesion: 0.07
Nodes (24): Settings, _activeWebView, _authService, _backupService, _cookieExportService, _cookieSearchTimer, _cookieService, _cookiesLoaded (+16 more)

### Community 19 - "IconService"
Cohesion: 0.11
Nodes (22): IconService, Bindings, Bitmap, Cache, DrawLock, _fontCollection, _fontMemory, IconFontFamily (+14 more)

### Community 21 - "History"
Cohesion: 0.08
Nodes (23): History, btnClearAll, btnCopy, btnDelete, btnOpen, btnOpenNewTab, cboDateFilter, cmsHistory (+15 more)

### Community 22 - "PasswordManagerService"
Cohesion: 0.15
Nodes (23): PasswordManagerService, _cachedCredentials, _credentialFilePath, _exceptionsFilePath, _storageService, AddBlockedSite(), DecryptPassword(), DeleteAllCredentialsAsync() (+15 more)

### Community 23 - "PrivateSessionService"
Cohesion: 0.10
Nodes (25): PrivateSessionService, New(), New(), _disposed, _environment, _lockStream, _rootFolder, _sessionFolder (+17 more)

### Community 24 - "System.Windows.Forms"
Cohesion: 0.11
Nodes (4): AdBlockRequestFilter, Attached, Contexts, IconToolStripRenderer

### Community 25 - "ftp"
Cohesion: 0.08
Nodes (22): ftp, Button1, Button2, Button3, Button4, Button5, Button6, components (+14 more)

### Community 26 - "AdBlockRuleSetBuilder"
Cohesion: 0.10
Nodes (20): AdBlockRuleSet, _allows, Empty, _hosts, _paths, ContainsAny(), HostOf(), ShouldBlock() (+12 more)

### Community 27 - "Bookmarks"
Cohesion: 0.14
Nodes (16): Bookmarks, Bookmarks_Load(), btnAddBookmark_Click(), btnAddFolder_Click(), btnEdit_Click(), CountBookmarkNodes(), FilterNode(), FormatDisplayText() (+8 more)

### Community 28 - "Form1_Load"
Cohesion: 0.09
Nodes (18): AddBrowserControl(), AddPendingTab(), ApplyIcons(), CreateNewTab(), DarkModeToolStripMenuItem_Click(), EnsureTabLoaded(), Form1_Load(), FullScreen() (+10 more)

### Community 29 - "MySettings"
Cohesion: 0.08
Nodes (24): My, MySettings, AdBlockerEnabled, CustomDnsServer, CustomProxyEnabled, CustomProxyHost, CustomProxyPort, DnsOverHttpsProvider (+16 more)

### Community 30 - "System.IO"
Cohesion: 0.12
Nodes (5): BlockedTrackerItem, Timestamp, Url, FtpSecurity, ResourceConsistencyTests

### Community 31 - "History"
Cohesion: 0.16
Nodes (17): History, _entryMap, btnCopy_Click(), btnDelete_Click(), cboDateFilter_SelectedIndexChanged(), FormatDisplayText(), GetDateFromEntry(), GetDomainFromUrl() (+9 more)

### Community 32 - "PrivateBrowserForm"
Cohesion: 0.10
Nodes (19): PrivateBrowserForm, btnBack, btnBookmark, btnForward, btnGo, btnHome, btnRefresh, components (+11 more)

### Community 33 - "UserScriptMatcherTests"
Cohesion: 0.12
Nodes (7): UserScriptMatcherTests, Glob_DoesNotMatch(), Glob_Matches(), Matches(), Pattern_DoesNotMatch(), Pattern_Matches(), UnusablePattern_MatchesNothing()

### Community 34 - "AdBlockerSettings"
Cohesion: 0.10
Nodes (17): AdBlockerSettings, btnCancel, btnOK, btnUpdateLists, chkEnableAdBlocker, chkShowBlockedCount, cmbUpdateSchedule, colEnabled (+9 more)

### Community 35 - "downman"
Cohesion: 0.10
Nodes (17): downman, BackgroundWorker1, btnCancel, btnDownload, Button1, components, Label1, Label2 (+9 more)

### Community 36 - "ThemeManager"
Cohesion: 0.12
Nodes (20): ThemeManager, DarkAccent, DarkBorder, DarkFormBg, DarkInputBg, DarkPanelBg, DarkSubText, DarkText (+12 more)

### Community 37 - "CookieViewer"
Cohesion: 0.13
Nodes (13): CookieViewer, SelNode, btnDelete_Click(), btnDeleteALL_Click(), BuildTreeImages(), DeleteCookie(), frmCookieViewer_Load(), LoadCookies() (+5 more)

### Community 38 - "PrivateBrowserForm"
Cohesion: 0.12
Nodes (9): PrivateBrowserForm, _cleanupDone, _cleanupStarted, _ignoredUrls, _isInitialized, _sessionService, btnForward_Click(), PrivateWebView_NavigationCompleted() (+1 more)

### Community 40 - "task_manager"
Cohesion: 0.12
Nodes (14): task_manager, Button1, ColumnHeader1, ColumnHeader2, ColumnHeader3, ColumnHeader4, ColumnHeader5, components (+6 more)

### Community 41 - "AboutBox"
Cohesion: 0.12
Nodes (13): AboutBox, Button1, components, Label2, Label4, Label5, Label6, Label7 (+5 more)

### Community 42 - "CookieViewer"
Cohesion: 0.12
Nodes (13): CookieViewer, btnDelete, btnDeleteALL, cmCookies, components, ImageList1, Label1, mnuDeleteCookie (+5 more)

### Community 43 - "SettingsService"
Cohesion: 0.19
Nodes (14): SettingsService, Cache, CacheLock, ReadOptions, _settingsFilePath, WriteOptions, CachedJson(), LoadSettings() (+6 more)

### Community 44 - "CredentialCaptureTests"
Cohesion: 0.23
Nodes (15): CredentialCaptureTests, Gate_AllowsOnePromptAtATime(), Gate_KeysAreCaseInsensitive(), Gate_MutesASite_TheUserDismissed_ForTheRestOfTheSession(), Gate_RefusesAnotherPrompt_UntilTheCooldownPasses(), Message(), Message_ClaimingAnotherOrigin_IsRejected(), Message_IsRejected_WhenNoScriptWasInjected() (+7 more)

### Community 45 - "FaviconServiceTests"
Cohesion: 0.26
Nodes (14): FaviconServiceTests, _cacheDir, _handler, GetFaviconAsync_Ico_ReturnsImage(), GetFaviconAsync_NetworkFailure_ReturnsNothingAndRetriesNextCall(), GetFaviconAsync_NonImageResponse_ReturnsNothingAndWritesNoCacheFile(), GetFaviconAsync_Png_ReturnsImageAndCachesToDisk(), GetFaviconAsync_RejectsNonHostname() (+6 more)

### Community 46 - "WindowsAuthenticationService"
Cohesion: 0.19
Nodes (16): WindowsAuthenticationService, cbSize, CREDUI_INFO, hbmBanner, hwndParent, pszCaptionText, pszMessageText, Authenticate() (+8 more)

### Community 48 - "DeferredSave"
Cohesion: 0.18
Nodes (11): DeferredSave, _delayMs, _save, _timer, Flush(), Request(), IsPending, HistoryRecorder (+3 more)

### Community 49 - "FormResourceTests"
Cohesion: 0.23
Nodes (12): FormResourceTests, BrandImageKeys, DownloadManager_HasNoBitmapIcon(), Form1_HasNoRemovedServices(), Form1_OnlyBrandBitmapsRemain(), Form1Menus_HaveNoEmojiText(), Form1Toolbar_HasNoBitmaps(), Form1Toolbar_HasNoEmojiText() (+4 more)

### Community 50 - "UserScriptMatcher"
Cohesion: 0.23
Nodes (13): UserScriptMatcher, DirectiveLine, HeaderBlock, MatchPatternShape, PortSuffix, BuildWrappedCode(), Escape(), EscapeWithWildcards() (+5 more)

### Community 51 - "AdBlockerSettings"
Cohesion: 0.19
Nodes (11): My, AdBlockerSettings, DefaultLists, AdBlockerSettings_Load(), btnOK_Click(), btnUpdateLists_Click(), PopulateGrid(), SaveConfig() (+3 more)

### Community 52 - "K-Browser.Tests"
Cohesion: 0.17
Nodes (10): net8.0-windows, k-browser, Microsoft.NET.Sdk, Microsoft.NET.Test.Sdk (17.11.1), Microsoft.Web.WebView2 (1.0.2903.40), System.Configuration.ConfigurationManager (8.0.0), System.Security.Cryptography.ProtectedData (8.0.0), xunit (2.9.2) (+2 more)

### Community 53 - "PrivacySettingsModel"
Cohesion: 0.17
Nodes (12): AppSettingsModel, PasswordSettingsModel, OfferAutoFill, RequireWindowsAuthentication, SavePasswords, PrivacySettingsModel, BlockThirdPartyCookies, ColumnWidths (+4 more)

### Community 54 - "Rss"
Cohesion: 0.17
Nodes (6): Rss, mRssUrl, tsCboFeeds_Click(), tsCboFeeds_SelectedIndexChanged(), tsRssGo_Click(), tvwRss_AfterSelect()

### Community 55 - "TabLifecycleManager"
Cohesion: 0.23
Nodes (12): TabLifecycleManager, BackgroundSince, IdleBeforeSuspend, SuspendedTabs, ApplyTabFadeState(), OnTabSelectionChanged(), ResumeTab(), SetMemoryTarget() (+4 more)

### Community 56 - "AdBlockRuleSetTests"
Cohesion: 0.19
Nodes (5): AdBlockRuleSetTests, DomainAnchor_BlocksTheHostAndItsSubdomains(), OddAddresses_AreNotBlockedAndDoNotThrow(), PathRule_MatchesRegardlessOfCase(), Rules()

### Community 57 - "HistoryRecorderTests"
Cohesion: 0.17
Nodes (4): HistoryRecorderTests, T0, Entries(), UrlMatch_IgnoresCase()

### Community 58 - "downman"
Cohesion: 0.17
Nodes (7): btnCancel_Click(), downman, whereToSave, BackgroundWorker1_DoWork(), btnCancel_Click(), btnDownload_Click(), btnCancel_Click()

### Community 59 - "CookieItem"
Cohesion: 0.17
Nodes (10): CookieItem, DisplayExpires, Domain, Expires, IsHttpOnly, IsSecure, Name, Path (+2 more)

### Community 60 - "FaviconService"
Cohesion: 0.20
Nodes (10): FaviconService, _cacheDirectory, _default, HostPattern, _http, _loads, Decode(), LoadAsync() (+2 more)

### Community 61 - "Form3"
Cohesion: 0.17
Nodes (9): Form3, Button1, Button2, CheckBox1, components, Label1, Label2, TextBox1 (+1 more)

### Community 62 - "Rss"
Cohesion: 0.17
Nodes (9): Rss, components, splitContainer1, toolStrip1, tsCboFeeds, tsRssGo, tsRssLocation, tvwRss (+1 more)

### Community 63 - "IconServiceRenderTests"
Cohesion: 0.24
Nodes (9): IconServiceRenderTests, Lime, GetIcon_AllEnumValuesRenderDistinctGlyphs(), GetIcon_BetweenDesignSizes_DrawsDesignUnscaledAndCentred(), GetIcon_DrawsInRequestedColor(), GetIcon_SmallSizesStayCrisp(), InkBounds(), Pixels() (+1 more)

### Community 64 - "AboutBox"
Cohesion: 0.18
Nodes (6): AboutBox, AboutBox_Load(), Label2_Click(), LinkLabel1_LinkClicked(), LinkLabel2_LinkClicked(), RichTextBox1_TextChanged()

### Community 65 - "BackupValidator"
Cohesion: 0.25
Nodes (10): BackupValidator, BooleanKeys, DangerousScheme, DriveRoot, SearchEngines, FilterSession(), IsAllowedHomePage(), IsAllowedStartUrl() (+2 more)

### Community 66 - "CapturePromptGate"
Cohesion: 0.18
Nodes (7): CapturePromptGate, _clock, _cooldown, _lastClosed, _lock, _muted, _open

### Community 67 - "task_manager"
Cohesion: 0.27
Nodes (8): Timer1_Tick(), task_manager, Button1_Click(), KillSelectedProcesses(), RefreshProcessList(), task_manager_Load(), Timer1_Tick(), ToolStripButton1_Click()

### Community 68 - "MyBase.Load"
Cohesion: 0.18
Nodes (7): mainForm_Load(), Phising, btnBack_Click(), btnIgnore_Click(), frmPhising_Load(), btnBack_Click(), Form1_Load()

### Community 69 - "Phising"
Cohesion: 0.18
Nodes (8): Phising, btnBack, btnIgnore, components, Label1, lbPhishing, Panel1, PictureBox1

### Community 70 - "SessionService"
Cohesion: 0.18
Nodes (3): SessionService, _sessionFilePath, SessionFilePath

### Community 71 - "PopulateCookiesGrid"
Cohesion: 0.18
Nodes (7): btnDeleteAllCookies_Click(), btnDeleteSelectedCookie_Click(), btnRefreshCookies_Click(), PopulateCookiesGrid(), RefreshCookiesGridAsync(), ScheduleCookieSearch(), txtCookieSearch_TextChanged()

### Community 72 - "AppManager"
Cohesion: 0.27
Nodes (5): AppManager, FixURL(), HomePageOrDefault(), NewTabUrl(), ResolveUrlOrSearch()

### Community 73 - "IsActiveTabWebView"
Cohesion: 0.22
Nodes (10): GetWebView2FromCore(), IncrementBlockedAdCount(), IsActiveTabWebView(), ResetProgressBar(), UpdateBlockedAdBadge(), WebView2_ContentLoading(), WebView2_DOMContentLoaded(), WebView2_NavigationCompleted() (+2 more)

### Community 74 - "IconBindingTests"
Cohesion: 0.33
Nodes (8): IconBindingTests, ApplyTheme_RecolorsBoundIcons(), AssertOpaquePixelsNear(), Disabled_UsesBlendedColor(), Reenabled_RestoresForeColor(), RefreshIcons_KeepsExplicitColor(), RefreshIcons_RecolorsAfterForeColorChange(), SetIcon_ToolStripButton_UsesForeColor()

### Community 75 - "Button1.Click"
Cohesion: 0.22
Nodes (6): Button1_Click(), Form4, Button1_Click(), gp, Button1_Click(), Button1_Click()

### Community 77 - "PrivacySettingsService"
Cohesion: 0.25
Nodes (4): PrivacySettingsService, _settingsService, ApplySettingsToActiveWebViews(), ApplyThirdPartyCookieBlocking()

### Community 80 - "AdBlockTrie"
Cohesion: 0.25
Nodes (4): AdBlockTrie, _count, Root, RuleCount

### Community 81 - "SecureStorageService"
Cohesion: 0.32
Nodes (6): SecureStorageService, Entropy, DecryptBytes(), EncryptBytes(), ExportToFile(), ImportFromFile()

### Community 82 - "LoadAllSettings"
Cohesion: 0.32
Nodes (6): btnResetSettings_Click(), btnRestoreBackup_Click(), FindActiveWebView(), LoadAllSettings(), LoadPrivacyTabSettingsAsync(), Settings_Load()

### Community 84 - "UserScriptManager"
Cohesion: 0.36
Nodes (8): UserScriptManager, _loading, LoadLock, CreateSampleUserScript(), EnsureLoadedAsync(), LoadScripts(), RegisterScriptsForTabAsync(), UserScriptsDir

### Community 85 - "btnOpen_Click"
Cohesion: 0.33
Nodes (4): btnOpen_Click(), OpenSelectedBookmarkInActiveTab(), tvBookmarks_NodeMouseDoubleClick(), btnOpen_Click()

### Community 86 - "CredentialEntry"
Cohesion: 0.29
Nodes (6): CredentialEntry, CreatedDate, LastUsed, Password, Username, Website

### Community 87 - "CloseCurrentTab"
Cohesion: 0.29
Nodes (4): CloseCurrentTab(), CloseTabToolStripMenuItem_Click(), DeleteTabToolStripMenuItem_Click(), ToolStripButton6_Click()

### Community 88 - "Form4"
Cohesion: 0.29
Nodes (4): Form4, Button1, components, OpenFileDialog1

### Community 89 - "gp"
Cohesion: 0.29
Nodes (4): gp, Button1, components, RichTextBox1

### Community 90 - "ListItem"
Cohesion: 0.29
Nodes (5): ListItem, _Text, _Value, Text, Value

### Community 91 - "Resources"
Cohesion: 0.29
Nodes (6): My.Resources, Resources, resourceCulture, resourceMan, Culture, ResourceManager

### Community 92 - "RestoreService"
Cohesion: 0.33
Nodes (4): RestoreService, _settingsService, RestoreBackupAsync(), ValidateBackupArchive()

### Community 93 - "PopulatePasswordsGrid"
Cohesion: 0.29
Nodes (4): btnDeleteAllPasswords_Click(), btnDeletePassword_Click(), PopulatePasswordsGrid(), txtPasswordSearch_TextChanged()

### Community 94 - "LoadTabContentAsync"
Cohesion: 0.29
Nodes (5): btnImportPasswords_Click(), dgvPasswords_CellDoubleClick(), LoadTabContentAsync(), RefreshPasswordsGridAsync(), TabControl1_SelectedIndexChanged()

### Community 95 - "SiteFilter"
Cohesion: 0.38
Nodes (6): SiteFilter, PortSuffix, SchemePrefix, IsFrameBlocked(), MatchesAny(), UrlMatchesEntry()

### Community 96 - "TabProcessManager"
Cohesion: 0.38
Nodes (6): TabProcessManager, LockObj, SharedEnvironmentTask, CreateIsolatedEnvironmentAsync(), CreateSharedEnvironmentAsync(), GetSharedEnvironmentAsync()

### Community 97 - "AppWideIconTests"
Cohesion: 0.33
Nodes (6): AppWideIconTests, AllowedBitmaps, AllowedGlyphStrings, StringLiteral, IsIconGlyph(), NoEmojiInUiStrings()

### Community 100 - "SettingsLayoutTests"
Cohesion: 0.67
Nodes (7): SettingsLayoutTests, C(), MemorySaver_IsOnThePerformanceTab(), NewTabChoice_IsOnTheBrowserTab(), OnSta(), PerformanceGroups_DoNotOverlap(), PreloadPages_SaysItNeedsARestart()

### Community 101 - "Form"
Cohesion: 0.29
Nodes (3): tw, components, WebBrowser1

### Community 103 - "tsmCopyUrl_Click"
Cohesion: 0.20
Nodes (3): tsmCopyUrl_Click(), tvBookmarks_DragOver(), tvBookmarks_ItemDrag()

### Community 104 - "BrowserInitializationService"
Cohesion: 0.47
Nodes (5): BrowserInitializationService, HostnamePattern, BuildProxyArgument(), CreateEnvironmentOptions(), IsValidProxyHost()

### Community 105 - "fb"
Cohesion: 0.33
Nodes (3): fb, components, WebBrowser1

### Community 106 - "Form12"
Cohesion: 0.33
Nodes (3): Form12, components, MonthCalendar1

### Community 108 - "SaveAllSettingsAsync"
Cohesion: 0.33
Nodes (4): btnApply_Click(), btnOK_Click(), SaveAllSettings(), SaveAllSettingsAsync()

### Community 109 - "BrowserSwitchesTests"
Cohesion: 0.60
Nodes (6): BrowserSwitchesTests, Args(), HardwareAccelerationOff_DisablesTheGpu(), NoFeatureSwitchesThatCancelOrDoNothing(), PreloadOff_TurnsDnsPrefetchingOff(), PreloadOn_LeavesDnsPrefetchingOn()

### Community 112 - "My"
Cohesion: 0.40
Nodes (3): My, MyApplication, MyApplication_Startup()

### Community 114 - "btnPrivateMode_Click"
Cohesion: 0.40
Nodes (3): btnPrivateMode_Click(), OpenPrivateWindow(), PrivateWindowToolStripMenuItem_Click()

### Community 115 - "ApplyDarkTitleBar"
Cohesion: 0.40
Nodes (4): ApplyDarkTitleBar(), DwmSetWindowAttribute(), PrivateBrowserForm_FormClosing(), ShowSessionClosedNotification()

### Community 116 - "PrivateBrowserForm_Load"
Cohesion: 0.40
Nodes (5): ApplyIcons(), ApplyZoomFromSettings(), ConfigurePrivateWebViewSettings(), InitializePrivateWebViewAsync(), PrivateBrowserForm_Load()

### Community 117 - "btnGo_Click"
Cohesion: 0.40
Nodes (3): btnGo_Click(), NavigateToAddress(), txtAddress_KeyDown()

### Community 118 - "LoadBlockedSites"
Cohesion: 0.40
Nodes (3): btnAddBlock_Click(), btnRemoveBlock_Click(), LoadBlockedSites()

### Community 119 - "LoadJsDisabledSites"
Cohesion: 0.40
Nodes (3): btnAddJsDomain_Click(), btnRemoveJsDomain_Click(), LoadJsDisabledSites()

### Community 121 - "IconToolStripRendererTests"
Cohesion: 0.70
Nodes (5): IconToolStripRendererTests, Contrast(), DarkMode_IconBackgroundsContrastWithDarkText(), IconBackgrounds(), LightMode_KeepsProfessionalColours()

### Community 122 - "Bookmarks.vb"
Cohesion: 0.50
Nodes (3): My, MySettings, BookmarksTreeData

### Community 125 - "Me.FormClosed"
Cohesion: 0.50
Nodes (3): Form1_FormClosed(), Settings_FormClosed(), task_manager_FormClosed()

### Community 129 - "CookieExportService"
Cohesion: 1.00
Nodes (3): CookieExportService, EscapeCsvField(), ExportToCsvAsync()

### Community 130 - "PageScanResult"
Cohesion: 0.67
Nodes (3): PageScanResult, DetectorInstalled, HasPasswordField

## Knowledge Gaps
- **60 isolated node(s):** `Never`, `NotNow`, `Save`, `ArrowClockwise`, `ArrowDownload` (+55 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1438 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **67 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Form1` connect `Solution Structure` to `Installer Build Script`, `Form1_FormClosing`, `LoadBrandIconsAsync`, `NavigateActiveTab`, `InitializeComponent`, `AboutToolStripMenuItem_Click`, `CalendarToolStripMenuItem_Click`, `CookieToolStripMenuItem_Click`, `CookieViewerToolStripMenuItem_Click`, `DownloadManagerToolStripMenuItem_Click`, `ExitToolStripMenuItem1_Click`, `System.Threading.Tasks`, `ExitToolStripMenuItem_Click`, `Form1_MouseMove`, `HideBarToolStripMenuItem_Click`, `InternetSettingsToolStripMenuItem_Click`, `NewWindowToolStripMenuItem_Click`, `SendALinkToolStripMenuItem_Click_1`, `SettingsToolStripMenuItem_Click`, `ShareThisOnToolStripMenuItem_Click`, `ShowNavigationToolStripMenuItem_Click`, `Form1_Load`, `ShowToolStripMenuItem_Click`, `TaskToolStripMenuItem_Click`, `ToolStripButton8_Click`, `ToolStripMenuItem2_Click`, `ToolStripMenuItem4_Click`, `ToolStripTextBox1_Click`, `ViewToolStripMenuItem1_Click`, `wb_ResizeEnd`, `task_manager`, `IsActiveTabWebView`, `CloseCurrentTab`, `btnPrivateMode_Click`, `Me.FormClosed`, `PrintToolStripMenuItem_Click`?**
  _High betweenness centrality (0.360) - this node is a cross-community bridge._
- **What connects `Never`, `NotNow`, `Save` to the rest of the system?**
  _60 weakly-connected nodes found - possible missing edges._
- **Should `.NET Project Dependencies` be split into smaller, more focused modules?**
  _Cohesion score 0.014084507042253521 - nodes in this community are weakly interconnected._
- **Why does `Form1` connect `.NET Project Dependencies` to `InitializeComponent`, `Form`?**
  _High betweenness centrality (0.256) - this node is a cross-community bridge._
- **Should `Test Framework Setup` be split into smaller, more focused modules?**
  _Cohesion score 0.015503875968992248 - nodes in this community are weakly interconnected._
- **Why does `New()` connect `InitializeComponent` to `Solution Structure`?**
  _High betweenness centrality (0.212) - this node is a cross-community bridge._
- **Should `Solution Structure` be split into smaller, more focused modules?**
  _Cohesion score 0.030303030303030304 - nodes in this community are weakly interconnected._