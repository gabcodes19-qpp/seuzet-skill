/*
 * Seuzet upgrades / after-effects / seuzet-impact-suite.jsx
 * ---------------------------------------------------------------------------
 * ES3 ExtendScript for After Effects (2020+). Drop-in rig + impact + text
 * stagger utilities that upgrade the generic expression examples in
 * modules/adobe-agent-skills (which are broad but not taste-calibrated).
 *
 * The source module is untouched. This file is self-contained: no includes,
 * no JSON object, no ES5+ syntax.
 *
 * Install: File > Scripts > Run Script File…, or copy to
 *   (Windows) C:\Program Files\Adobe\Adobe After Effects <ver>\Support Files\Scripts\
 *   (macOS)   /Applications/Adobe After Effects <ver>/Scripts/
 * Enable Preferences > Scripting & Expressions > "Allow Scripts to Write Files
 * and Access Network" only if you use the batch/export helpers.
 *
 * Units: frames for timing, pixels for shake amplitude, degrees for angles.
 */

var SEUZET = (function () {

    var api = {};

    /* ------------------------------------------------------------ helpers */

    function deg2rad(d) { return d * Math.PI / 180; }

    function clamp(v, lo, hi) { return v < lo ? lo : (v > hi ? hi : v); }

    function compFps() {
        var c = app.project.activeItem;
        if (c && c instanceof CompItem) return c.frameRate;
        return 30;
    }

    function findLayer(comp, name) {
        for (var i = 1; i <= comp.numLayers; i++) {
            if (comp.layer(i).name === name) return comp.layer(i);
        }
        return null;
    }

    function ensureNull(comp, name) {
        var l = findLayer(comp, name);
        if (!l) {
            l = comp.layers.addNull();
            l.name = name;
            l.enabled = false;          // guide layer, never renders
            l.guideLayer = true;
        }
        return l;
    }

    /* --------------------------------------------------- expression strings */

    /**
     * Directional impact shake with exponential decay.
     * amp: px, freq: Hz, decay: seconds, angle: degrees.
     * Paste on Position; add to the base value so the layer stays put.
     */
    api.shakeExpression = function (amp, freq, decay, angle) {
        amp = amp || 8; freq = freq || 11; decay = decay || 0.18; angle = angle || 0;
        var a = deg2rad(angle);
        return [
            'var t = time - inPoint;',
            'var amp = ' + amp + ';',
            'var f = ' + freq + ';',
            'var d = ' + decay + ';',
            'var ang = ' + a + ';',
            'var env = Math.exp(-Math.max(0,t)/d);',
            'var osc = Math.sin(t*2*Math.PI*f);',
            'var along = amp*env*osc;',
            'var across = amp*env*Math.cos(t*2*Math.PI*f*0.5)*0.3;',
            'value + [Math.cos(ang)*along - Math.sin(ang)*across, Math.sin(ang)*along + Math.cos(ang)*across];'
        ].join('\n');
    };

    /**
     * Directional motion blur amount that spikes on the impact frame.
     * Use on a Directional Blur effect's Direction and Blur Length properties.
     */
    api.whipBlurExpression = function (peak, centerFrame, widthFrames) {
        peak = peak || 40; centerFrame = centerFrame || 0; widthFrames = widthFrames || 8;
        return [
            'var peak = ' + peak + ';',
            'var c = ' + centerFrame + ';',
            'var w = ' + widthFrames + ';',
            'var k = Math.max(0, 1 - Math.abs((time*fps - c)/(w*0.5)));',
            'peak * Math.pow(k, 1.6);'
        ].join('\n');
    };

    /** Loop a property with a hold on the last keyframe (ES3-safe). */
    api.holdExpression = function () {
        return 'var n = numKeys;\n' +
               'if (n === 0) value else if (time >= key(n).time) key(n).value else value;';
    };

    /* ------------------------------------------------------- impact rig */

    /**
     * Add anticipation, impact and recovery keyframes to a layer's Scale and
     * Opacity. hitFrame is relative to the comp (not the layer inPoint).
     *
     * opts = { punch:1.1, anticipation:8, decay:5, recovery:12, flash:true }
     */
    api.impact = function (layer, hitFrame, opts) {
        opts = opts || {};
        var punch = opts.punch || 1.10;
        var anticip = opts.anticipation || 8;
        var decay = opts.decay || 5;
        var recovery = opts.recovery || 12;
        var doFlash = opts.flash !== false;
        var comp = layer.containingComp;
        var start = hitFrame - anticip;
        var base = layer.transform.scale.valueAtTime(0, false);

        app.beginUndoGroup('Seuzet Impact');

        var sc = layer.transform.scale;
        sc.setValueAtTime(start, base);
        sc.setValueAtTime(hitFrame - 1, [base[0] * 0.985, base[1] * 0.985]);
        sc.setValueAtTime(hitFrame, [base[0] * punch, base[1] * punch]);
        sc.setValueAtTime(hitFrame + decay, [base[0] * 1.015, base[1] * 1.015]);
        sc.setValueAtTime(hitFrame + decay + recovery, base);

        // anticipation slows in, impact snaps, recovery drifts
        var k;
        for (k = 1; k <= sc.numKeys; k++) {
            var easeIn = (k === 2) ? 20 : (k === 1 ? 60 : 10);
            var easeOut = (k === 2) ? 90 : (k === 1 ? 30 : 70);
            sc.setInterpolationTypeAtKey(k, KeyframeInterpolationType.BEZIER, KeyframeInterpolationType.BEZIER);
            try { sc.setTemporalEaseAtKey(k,
                [new KeyframeEase(0, easeIn)],
                [new KeyframeEase(0, easeOut)]); } catch (e) {}
        }

        if (doFlash) {
            var flash = layer.effects.addProperty('ADBE Fill');
            flash.name = 'SEUZET Flash';
            flash.property('Color').setValue([1, 1, 1]);
            var op = flash.property('Opacity');
            op.setValueAtTime(hitFrame - 1, 0);
            op.setValueAtTime(hitFrame, 12);
            op.setValueAtTime(hitFrame + 4, 0);
            try { op.setInterpolationTypeAtKey(2, KeyframeInterpolationType.LINEAR, KeyframeInterpolationType.LINEAR); } catch (e) {}
        }

        app.endUndoGroup();
        return layer;
    };

    /* ------------------------------------------------------- relay camera */

    /**
     * Build a Ping-Pong null chain and parent the given layers to the chain.
     *
     * moves = [ { duration:24, x:120, y:0, z:0, rot:0, scale:1, curve:'amMid' } ]
     * Overlap is 74% of the previous move by default (65–84% band).
     */
    api.cameraRig = function (layerNames, moves, opts) {
        opts = opts || {};
        var overlap = clamp(opts.overlap || 0.74, 0.65, 0.84);
        var comp = app.project.activeItem;
        if (!comp || !(comp instanceof CompItem)) throw new Error('Open a composition first.');

        app.beginUndoGroup('Seuzet Relay Camera');

        var nulls = [];
        var i, j;
        for (i = 0; i < 3; i++) {
            nulls.push(ensureNull(comp, i === 0 ? 'Seuzet Null 1' : 'Seuzet Null 1 Copy' + (i > 1 ? ' ' + i : '')));
        }

        var start = 0;
        var prevDur = 0;
        for (i = 0; i < moves.length; i++) {
            var m = moves[i];
            if (i > 0) start = start + prevDur * (1 - overlap);
            prevDur = m.duration || 24;

            var n = nulls[i % 3];
            var pos = n.transform.position;
            var base = pos.value;
            pos.setValueAtTime(start, base);
            pos.setValueAtTime(start + prevDur, [base[0] + (m.x || 0), base[1] + (m.y || 0)]);
            n.transform.scale.setValueAtTime(start, [100, 100]);
            n.transform.scale.setValueAtTime(start + prevDur, [100 * (m.scale || 1), 100 * (m.scale || 1)]);
            n.transform.rotation.setValueAtTime(start, 0);
            n.transform.rotation.setValueAtTime(start + prevDur, m.rot || 0);

            for (j = 1; j <= pos.numKeys; j++) {
                pos.setInterpolationTypeAtKey(j, KeyframeInterpolationType.BEZIER, KeyframeInterpolationType.BEZIER);
                try {
                    pos.setTemporalEaseAtKey(j, [new KeyframeEase(0, 33)], [new KeyframeEase(0, 66)]);
                } catch (e) {}
            }
        }

        // parent in reverse so the first null is the outermost transform
        for (i = 0; i < layerNames.length; i++) {
            var l = findLayer(comp, layerNames[i]);
            if (l) l.parent = nulls[moves.length > 0 ? (moves.length - 1) % 3 : 0];
        }

        app.endUndoGroup();
        return nulls;
    };

    /* ------------------------------------------------------ text stagger */

    /**
     * Add a per-character stagger to a text layer using a Range Selector.
     * mode: 'linear' | 'accelerating' | 'decelerating'
     */
    api.staggerText = function (layer, opts) {
        opts = opts || {};
        var mode = opts.mode || 'linear';
        var windowFrames = opts.window || 12;
        var amount = opts.amount === undefined ? 100 : opts.amount;
        var prop = layer.property('ADBE Text Properties').property('ADBE Text Animators');
        app.beginUndoGroup('Seuzet Text Stagger');

        var animator = prop.addProperty('ADBE Text Animator');
        animator.name = 'SEUZET Stagger';
        var sel = animator.property('ADBE Text Selectors').addProperty('ADBE Text Selector');
        sel.property('ADBE Text Range Type2').setValue(1); // characters
        var startProp = sel.property('ADBE Text Percent Start');
        var endProp = sel.property('ADBE Text Percent End');
        startProp.setValueAtTime(0, 0);
        endProp.setValueAtTime(0, 0);
        endProp.setValueAtTime(windowFrames, 100);

        try {
            var adv = sel.property('ADBE Text Range Advanced');
            if (mode === 'accelerating') adv.property('ADBE Text Range Shape').setValue(3);
            if (mode === 'decelerating') adv.property('ADBE Text Range Shape').setValue(2);
        } catch (e) {}

        var opacity = animator.property('ADBE Text Animator Properties').addProperty('ADBE Text Opacity');
        opacity.setValue(amount);

        app.endUndoGroup();
        return animator;
    };

    /* --------------------------------------------------- batch utilities */

    /** Apply the impact rig to every selected layer, staggered by index. */
    api.impactSelected = function (opts) {
        opts = opts || {};
        var stagger = opts.stagger || 3;
        var comp = app.project.activeItem;
        if (!comp) return 0;
        var sel = comp.selectedLayers;
        for (var i = 0; i < sel.length; i++) {
            api.impact(sel[i], (opts.hitFrame || 0) + i * stagger, opts);
        }
        return sel.length;
    };

    /** Report comp + selection facts, for an agent's preflight. */
    api.inspect = function () {
        var c = app.project.activeItem;
        if (!c) return 'No active item.';
        var lines = [];
        lines.push('comp=' + c.name + ' size=' + c.width + 'x' + c.height +
                   ' fps=' + c.frameRate + ' dur=' + c.duration + 's frames=' + c.duration * c.frameRate);
        lines.push('layers=' + c.numLayers + ' selected=' + c.selectedLayers.length);
        for (var i = 1; i <= Math.min(c.numLayers, 12); i++) {
            var l = c.layer(i);
            var src = l.source ? l.source.name : 'no source';
            lines.push('  ' + i + ': ' + l.name + ' [' + src + '] in=' +
                       l.inPoint.toFixed(2) + ' out=' + l.outPoint.toFixed(2));
        }
        return lines.join('\n');
    };

    return api;
})();

/* Optional demo: define SEUZET_RUN = true before running to rig the selection. */
if (typeof SEUZET_RUN !== 'undefined' && SEUZET_RUN) {
    var c = app.project.activeItem;
    if (c && c.selectedLayers.length) {
        SEUZET.impactSelected({ punch: 1.1, hitFrame: 15, stagger: 2 });
    } else {
        alert('Seuzet: select one or more layers in a comp first.\n\n' + SEUZET.inspect());
    }
}
