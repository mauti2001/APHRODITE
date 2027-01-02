#include "macros/scrcmd.inc"
#include "res/text/bank/aphrodite_intro.h"

/*
 * APHRODITE opening sequence — source overlay for pret/pokeplatinum.
 * This script is intentionally kept as an overlay until the upstream source
 * is vendored/pinned and the new map, text bank, flags and event registration
 * are added together. Do not treat this file alone as a compiled game change.
 */

    ScriptEntry AphroditeIntro
    ScriptEntryEnd

AphroditeIntro:
    LockAll
    FadeScreen FADE_TO_BLACK
    WaitFadeScreen
    Message AphroditeIntro_Text_LegendOne
    WaitButton
    Message AphroditeIntro_Text_LegendTwo
    WaitButton
    Message AphroditeIntro_Text_LegendThree
    WaitButton
    FadeScreen FADE_FROM_BLACK
    WaitFadeScreen
    Message AphroditeIntro_Text_ChildOne
    WaitButton
    Message AphroditeIntro_Text_ChildTwo
    WaitButton
    Message AphroditeIntro_Text_Omen
    WaitButton
    Message AphroditeIntro_Text_OrionOne
    WaitButton
    Message AphroditeIntro_Text_OrionTwo
    WaitButton
    Message AphroditeIntro_Text_PlayerQuestion
    WaitButton
    Message AphroditeIntro_Text_OrionAnswer
    WaitButton
    Message AphroditeIntro_Text_Zero
    WaitButton
    Message AphroditeIntro_Text_OrionWarning
    WaitButton
    Message AphroditeIntro_Text_Invitation
    WaitButton
    CloseMessage
    ReleaseAll
    End
