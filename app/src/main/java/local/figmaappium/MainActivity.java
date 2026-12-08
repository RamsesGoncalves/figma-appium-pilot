package local.figmaappium;

import android.app.Activity;
import android.os.Bundle;
import android.view.View;
import android.view.ViewGroup;
import android.widget.Button;
import android.widget.EditText;
import android.widget.LinearLayout;
import android.widget.TextView;

public final class MainActivity extends Activity {
    private LinearLayout root;
    private EditText username;
    private EditText password;
    private TextView feedback;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        showLogin();
    }

    private void showLogin() {
        root = new LinearLayout(this); root.setOrientation(LinearLayout.VERTICAL); root.setPadding(24, 24, 24, 24);
        TextView title = new TextView(this); title.setText("Welcome"); title.setContentDescription("Welcome"); root.addView(title);
        username = new EditText(this); username.setSingleLine(true); username.setHint("Username"); username.setContentDescription("Username"); username.setId(View.generateViewId()); root.addView(username);
        password = new EditText(this); password.setSingleLine(true); password.setHint("Password"); password.setContentDescription("Password"); password.setInputType(129); root.addView(password);
        Button submit = new Button(this); submit.setText("Sign in"); submit.setContentDescription("Sign in"); root.addView(submit);
        feedback = new TextView(this); feedback.setVisibility(View.GONE); root.addView(feedback);
        submit.setOnClickListener(v -> submit());
        setContentView(root);
    }

    private void submit() {
        String user = username.getText().toString(); String pass = password.getText().toString();
        if (user.isEmpty() || pass.isEmpty()) { feedback.setText("Required field"); feedback.setVisibility(View.VISIBLE); return; }
        if ("demo".equals(user) && "demo123".equals(pass)) { showHome(); return; }
        feedback.setText("Invalid credentials"); feedback.setVisibility(View.VISIBLE);
    }

    private void showHome() {
        root = new LinearLayout(this); root.setOrientation(LinearLayout.VERTICAL); root.setPadding(24, 24, 24, 24);
        TextView home = new TextView(this); home.setText("Home"); home.setContentDescription("Home"); root.addView(home);
        setContentView(root);
    }
}
