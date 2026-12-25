#
# TWRP device tree for Redmi Note 13 Pro+ 5G (zircon)
# Maintainer: NixzKyu
# Base: mominqimiang
# SPDX-License-Identifier: Apache-2.0
#

LOCAL_PATH := $(call my-dir)

ifeq ($(TARGET_DEVICE),zircon)
include $(call all-subdir-makefiles,$(LOCAL_PATH))
endif
