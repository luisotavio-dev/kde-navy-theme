// Layout padrão do tema Navy: barra superior + dock inferior + widgets da área de trabalho.
var known = knownWidgetTypes;
function has(p) { return known.indexOf(p) >= 0; }

// --- Área de trabalho: papel de parede (alterna claro/escuro) e widgets ---
desktopsForActivity(currentActivity()).forEach(function (d) {
    d.wallpaperPlugin = "org.kde.image";
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    d.writeConfig("Image", "file://" + userDataPath() + "/.local/share/wallpapers/Adwaita/");
    d.currentConfigGroup = ["General"];
    d.writeConfig("iconSize", 1);
    d.writeConfig("labelWidth", 0);
    d.writeConfig("textLines", 2);
});
var desk = desktopsForActivity(currentActivity())[0];
if (desk) {
    var sw = screenGeometry(desk.screen).width;
    if (has("io.github.akitaonrails.ai-usagebar"))
        desk.addWidget("io.github.akitaonrails.ai-usagebar", sw - 304, 16, 288, 400);
    if (has("local.hydrate"))
        desk.addWidget("local.hydrate", sw - 336, 432, 320, 416);
}

// --- Barra superior ---
var top = new Panel;
top.location = "top";
top.height = 24;
try { top.floating = false; } catch (e) {}
try { top.opacity = "translucent"; } catch (e) {}

top.addWidget("org.kde.plasma.kickoff");
top.addWidget("org.kde.plasma.panelspacer");
var clock = top.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("autoFontAndSize", false);
clock.writeConfig("fontSize", 11);
clock.writeConfig("boldText", true);
clock.writeConfig("fontWeight", 700);
clock.writeConfig("showDate", true);
clock.writeConfig("dateDisplayFormat", 1);
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "d 'de' MMM");
top.addWidget("org.kde.plasma.panelspacer");
if (has("local.topstats")) top.addWidget("local.topstats");

var tray = top.addWidget("org.kde.plasma.systemtray");
// A bandeja é uma containment aninhada: escrever direto no arquivo de config.
var trayCfg = ConfigFile("plasma-org.kde.plasma.desktop-appletsrc", "Containments");
trayCfg = ConfigFile(trayCfg, String(top.id));
trayCfg = ConfigFile(trayCfg, "Applets");
trayCfg = ConfigFile(trayCfg, String(tray.id));
trayCfg = ConfigFile(trayCfg, "General");
trayCfg.writeEntry("iconSpacing", 1);
trayCfg.writeEntry("shownItems", "org.kde.plasma.networkmanagement,org.kde.plasma.volume,org.kde.plasma.bluetooth");
trayCfg.writeEntry("hiddenItems", "org.kde.kdeconnect,org.kde.plasma.clipboard,org.kde.plasma.manage-inputmethod,org.kde.plasma.keyboardindicator,org.kde.plasma.weather,org.kde.kscreen,org.kde.plasma.dwellclicker,org.kde.plasma.keyboardlayout,org.kde.plasma.brightness,org.kde.plasma.battery,org.kde.plasma.notifications");
top.addWidget("org.kde.plasma.showdesktop");

// --- Dock inferior ---
var dock = new Panel;
dock.location = "bottom";
dock.height = 48;
try { dock.floating = true; } catch (e) {}
try { dock.lengthMode = "fit"; } catch (e) {}
try { dock.opacity = "translucent"; } catch (e) {}
var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", "preferred://filemanager,preferred://browser,applications:org.kde.konsole.desktop");
tasks.writeConfig("iconSpacing", 0);
