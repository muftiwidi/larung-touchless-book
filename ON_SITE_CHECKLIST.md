# Day 5: On-Site Calibration & Testing Checklist

## Pre-Deployment Setup
- [ ] Leap Motion controller mounted at eye-level height
- [ ] Controller angle optimized for user interaction zone
- [ ] USB connection stable and verified in Ultraleap Control Panel
- [ ] Projector aligned and focused
- [ ] Fullscreen borderless mode configured

## Lighting & Environment
- [ ] Ambient lighting minimized
- [ ] Test under actual venue lighting conditions
- [ ] No direct sunlight or IR interference on Leap sensor
- [ ] Backup lighting plan if needed

## Performance Verification
- [ ] Latency test: swipe-to-transition < 80ms target
- [ ] CPU/GPU monitoring during operation
- [ ] Frame rate stable (60 fps target)
- [ ] Memory usage acceptable for 8–10 hour run
- [ ] No memory leaks observed

## Interaction Tuning
- [ ] SwipeParams thresholds calibrated for venue
  - `min_speed`: adjust for user comfort
  - `min_distance`: tune for reliability
  - `debounce_ms`: prevent double-triggers
  - `palm_normal_z_max`: facing constraint
- [ ] False positive rate acceptable (<5%)
- [ ] Test with multiple users (different hand sizes/speeds)
- [ ] Gesture recognition consistent across interaction box

## Content & Audio
- [ ] All page images loaded correctly
- [ ] Image resolution optimized for projector
- [ ] Audio crossfade smooth and balanced
- [ ] Volume levels appropriate for venue
- [ ] No audio clipping or distortion

## Endurance Testing
- [ ] 8–10 hour soak test scheduled
- [ ] Auto-restart mechanism if needed
- [ ] Log file monitoring (`app.log`)
- [ ] Thermal monitoring (device temperature)
- [ ] Network stability if remote monitoring

## Emergency Procedures
- [ ] Fallback to keyboard control documented
- [ ] Restart procedure clear
- [ ] Technical contact available
- [ ] Backup hardware on-site

## Sign-Off
- Date: ___________
- Venue: ___________
- Tested by: ___________
- Issues noted: ___________
- Approved for deployment: [ ]
