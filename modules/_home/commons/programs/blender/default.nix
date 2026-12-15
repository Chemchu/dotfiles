{
  pkgs,
  lib,
  ...
}: let
  blender = pkgs.blender;
  configDir = "blender/${lib.versions.majorMinor blender.version}";
in {
  home.packages = [blender];

  xdg.configFile."${configDir}/scripts/startup/mode_header_color.py".source = ./mode_header_color.py;
}
